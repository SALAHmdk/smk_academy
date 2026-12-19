package com.smktech.livareo.data.remote

import com.smktech.livareo.domain.model.LatLng
import com.smktech.livareo.domain.optimization.LocalOptimizer
import com.smktech.livareo.domain.optimization.OptProblem
import com.smktech.livareo.domain.optimization.OptResult
import com.smktech.livareo.domain.optimization.RouteOptimizer
import com.smktech.livareo.domain.optimization.ScheduleEvaluator
import com.smktech.livareo.domain.optimization.TravelMatrix
import com.smktech.livareo.domain.optimization.Unassigned
import com.smktech.livareo.domain.optimization.UnassignedReason
import com.smktech.livareo.domain.model.SequenceConstraint
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import kotlinx.serialization.json.Json
import kotlinx.serialization.json.JsonArray
import kotlinx.serialization.json.JsonNull
import kotlinx.serialization.json.addJsonObject
import kotlinx.serialization.json.buildJsonArray
import kotlinx.serialization.json.buildJsonObject
import kotlinx.serialization.json.doubleOrNull
import kotlinx.serialization.json.int
import kotlinx.serialization.json.intOrNull
import kotlinx.serialization.json.jsonArray
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.jsonPrimitive
import kotlinx.serialization.json.put
import kotlinx.serialization.json.putJsonArray
import kotlinx.serialization.json.putJsonObject
import okhttp3.MediaType.Companion.toMediaType
import okhttp3.OkHttpClient
import okhttp3.Request
import okhttp3.RequestBody.Companion.toRequestBody
import java.io.IOException
import java.util.Locale

/** Fournit une matrice de temps/distances routiers. */
interface MatrixProvider {
    val name: String
    suspend fun matrix(points: List<LatLng>): TravelMatrix
}

/**
 * OSRM (/table) : temps et distances sur le réseau routier OpenStreetMap, sens uniques compris.
 * Les grandes tournées sont découpées en blocs pour respecter la limite --max-table-size du serveur.
 */
class OsrmClient(
    private val client: OkHttpClient,
    private val baseUrl: String,
    private val json: Json,
    private val maxTableSize: Int = 100,
) : MatrixProvider {
    override val name: String = "OSRM"
    private val base = baseUrl.trimEnd('/')

    override suspend fun matrix(points: List<LatLng>): TravelMatrix = withContext(Dispatchers.IO) {
        val n = points.size
        val dur = IntArray(n * n)
        val dist = IntArray(n * n)
        val block = (maxTableSize / 2).coerceAtLeast(2)
        val chunks = points.indices.chunked(block)
        for (src in chunks) for (dst in chunks) {
            val coordsIdx = (src + dst).distinct()
            val local = coordsIdx.withIndex().associate { it.value to it.index }
            val coords = coordsIdx.joinToString(";") { fmt(points[it]) }
            val url = "$base/table/v1/driving/$coords?annotations=duration,distance" +
                "&sources=${src.joinToString(";") { local.getValue(it).toString() }}" +
                "&destinations=${dst.joinToString(";") { local.getValue(it).toString() }}"
            val root = json.parseToJsonElement(get(client, url)).jsonObject
            if (root["code"]?.jsonPrimitive?.content != "Ok") throw IOException("OSRM : ${root["message"]?.jsonPrimitive?.content ?: root["code"]}")
            val d = root["durations"]!!.jsonArray
            val m = root["distances"]?.jsonArray
            src.forEachIndexed { si, i ->
                val row = d[si].jsonArray
                val drow = m?.get(si)?.jsonArray
                dst.forEachIndexed { di, j ->
                    val v = row[di]
                    // null = point injoignable par la route : coût très élevé, signalé à l'optimisation.
                    dur[i * n + j] = if (v is JsonNull) UNREACHABLE else v.jsonPrimitive.doubleOrNull?.toInt() ?: UNREACHABLE
                    dist[i * n + j] = drow?.get(di)?.let { if (it is JsonNull) UNREACHABLE else it.jsonPrimitive.doubleOrNull?.toInt() } ?: 0
                }
            }
        }
        TravelMatrix(n, dur, dist, approximate = false, provider = "OSRM")
    }

    /** Géométrie routière (polyline6) passant par les points, découpée par segments de 80 points. */
    suspend fun routeGeometry(points: List<LatLng>): List<String> = withContext(Dispatchers.IO) {
        if (points.size < 2) return@withContext emptyList()
        val segments = mutableListOf<String>()
        var i = 0
        while (i < points.size - 1) {
            val part = points.subList(i, minOf(points.size, i + 80))
            val url = "$base/route/v1/driving/${part.joinToString(";") { fmt(it) }}?overview=full&geometries=polyline6&steps=false"
            val root = json.parseToJsonElement(get(client, url)).jsonObject
            if (root["code"]?.jsonPrimitive?.content == "Ok") {
                root["routes"]?.jsonArray?.firstOrNull()?.jsonObject?.get("geometry")?.jsonPrimitive?.content?.let { segments += it }
            }
            i += part.size - 1
        }
        segments
    }

    companion object {
        const val UNREACHABLE = 10_000_000
        fun fmt(p: LatLng) = String.format(Locale.US, "%.6f,%.6f", p.lng, p.lat)
    }
}

/** Décodage d'une polyline encodée (précision 6 pour OSRM polyline6). */
object Polyline {
    fun decode(encoded: String, precision: Int = 6): List<LatLng> {
        val factor = Math.pow(10.0, precision.toDouble())
        val out = ArrayList<LatLng>()
        var index = 0; var lat = 0L; var lng = 0L
        while (index < encoded.length) {
            var result = 0L; var shift = 0; var b: Int
            do { b = encoded[index++].code - 63; result = result or ((b and 0x1f).toLong() shl shift); shift += 5 } while (b >= 0x20 && index < encoded.length)
            lat += if (result and 1L != 0L) (result shr 1).inv() else result shr 1
            result = 0L; shift = 0
            do { b = encoded[index++].code - 63; result = result or ((b and 0x1f).toLong() shl shift); shift += 5 } while (b >= 0x20 && index < encoded.length)
            lng += if (result and 1L != 0L) (result shr 1).inv() else result shr 1
            out += LatLng(lat / factor, lng / factor)
        }
        return out
    }
}

/**
 * Client VROOM (moteur VRP open source, auto-hébergé par SMKTECH).
 * La matrice routière est fournie à VROOM : il n'a pas besoin de son propre accès OSRM.
 * Contraintes non gérées par VROOM (arrêts verrouillés, premier/dernier, créneaux souhaités) :
 * [supports] renvoie false et le moteur local prend le relais.
 */
class VroomOptimizer(
    private val client: OkHttpClient,
    private val url: String,
    private val json: Json,
) : RouteOptimizer {
    override val name = "VROOM"

    override fun supports(problem: OptProblem): Boolean = problem.stops.none {
        it.locked || it.sequence != SequenceConstraint.NONE || (!it.hardWindow && it.windowEnd != null) || it.mustFollow != null
    } && problem.mode != com.smktech.livareo.domain.model.OptimizationMode.MANUAL

    fun buildRequest(p: OptProblem): String {
        val m = p.matrix
        val body = buildJsonObject {
            putJsonArray("vehicles") {
                addJsonObject {
                    put("id", 1)
                    put("profile", "car")
                    put("start_index", p.startIndex)
                    p.endIndex?.let { put("end_index", it) }
                    p.capacity?.let { putJsonArray("capacity") { add(kotlinx.serialization.json.JsonPrimitive(it)) } }
                    if (p.breaks.isNotEmpty()) putJsonArray("breaks") {
                        p.breaks.forEachIndexed { i, b ->
                            addJsonObject {
                                put("id", i + 1)
                                putJsonArray("time_windows") { add(buildJsonArray { add(kotlinx.serialization.json.JsonPrimitive(b.earliestStart)); add(kotlinx.serialization.json.JsonPrimitive(b.latestStart)) }) }
                                put("service", b.durationSec)
                            }
                        }
                    }
                }
            }
            putJsonArray("jobs") {
                p.stops.forEachIndexed { i, s ->
                    addJsonObject {
                        put("id", i + 1)
                        put("location_index", s.matrixIndex)
                        put("service", s.serviceSec)
                        put("priority", s.priority.weight * 50)
                        if (p.capacity != null) putJsonArray(if (s.isPickup) "pickup" else "delivery") { add(kotlinx.serialization.json.JsonPrimitive(s.demand)) }
                        if (s.windowStart != null || s.windowEnd != null) putJsonArray("time_windows") {
                            add(buildJsonArray {
                                add(kotlinx.serialization.json.JsonPrimitive(s.windowStart ?: 0))
                                add(kotlinx.serialization.json.JsonPrimitive(s.windowEnd ?: 86_400 * 2))
                            })
                        }
                    }
                }
            }
            putJsonObject("matrices") {
                putJsonObject("car") {
                    put("durations", JsonArray((0 until m.size).map { i -> JsonArray((0 until m.size).map { j -> kotlinx.serialization.json.JsonPrimitive(m.duration(i, j)) }) }))
                    put("distances", JsonArray((0 until m.size).map { i -> JsonArray((0 until m.size).map { j -> kotlinx.serialization.json.JsonPrimitive(m.distance(i, j)) }) }))
                }
            }
        }
        return body.toString()
    }

    override suspend fun optimize(problem: OptProblem): OptResult = withContext(Dispatchers.IO) {
        val started = System.currentTimeMillis()
        val req = Request.Builder().url(url).post(buildRequest(problem).toRequestBody("application/json".toMediaType())).build()
        val body = client.newCall(req).execute().use { r ->
            if (!r.isSuccessful) throw IOException("VROOM HTTP ${r.code}")
            r.body?.string() ?: throw IOException("Réponse VROOM vide")
        }
        parseResponse(problem, body, System.currentTimeMillis() - started)
    }

    fun parseResponse(problem: OptProblem, body: String, elapsed: Long): OptResult {
        val root = json.parseToJsonElement(body).jsonObject
        if (root["code"]?.jsonPrimitive?.intOrNull != 0) throw IOException("VROOM : ${root["error"]?.jsonPrimitive?.content}")
        val steps = root["routes"]?.jsonArray?.firstOrNull()?.jsonObject?.get("steps")?.jsonArray.orEmpty()
        val order = steps.filter { it.jsonObject["type"]?.jsonPrimitive?.content == "job" }
            .map { it.jsonObject["id"]!!.jsonPrimitive.int - 1 }
        val unassigned = root["unassigned"]?.jsonArray.orEmpty().map { u ->
            val idx = u.jsonObject["id"]!!.jsonPrimitive.int - 1
            val s = problem.stops[idx]
            val reason = if (s.windowEnd != null) UnassignedReason.WINDOW_CONFLICT else UnassignedReason.CAPACITY
            Unassigned(s.id, reason, "Non planifiable par VROOM avec les contraintes actuelles.")
        }
        val eval = ScheduleEvaluator(problem)
        val schedule = eval.simulate(order.toIntArray())
        val kept = order.toHashSet()
        val initial = eval.simulate(problem.stops.indices.filter { it in kept }.toIntArray())
        return OptResult(order.map { problem.stops[it].id }, unassigned, schedule, initial, problem.matrix.approximate, name, elapsedMs = elapsed)
    }
}

/** Choisit le moteur : VROOM s'il est configuré et compatible, sinon le moteur local (repli aussi en cas d'erreur réseau). */
class OptimizerSelector(private val local: LocalOptimizer = LocalOptimizer()) {
    suspend fun optimize(problem: OptProblem, vroom: VroomOptimizer?): OptResult {
        if (vroom != null && vroom.supports(problem)) {
            val result = runCatching { vroom.optimize(problem) }
            result.getOrNull()?.let { return it }
            val fallback = local.optimize(problem)
            return fallback.copy(notes = fallback.notes + "VROOM injoignable (${result.exceptionOrNull()?.message}) : moteur local utilisé.")
        }
        val res = local.optimize(problem)
        return if (vroom != null) res.copy(notes = res.notes + "Contraintes avancées (verrous, premier/dernier, créneaux souhaités) : moteur local utilisé.") else res
    }
}
