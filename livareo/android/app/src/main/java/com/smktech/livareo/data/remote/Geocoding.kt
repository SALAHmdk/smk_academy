package com.smktech.livareo.data.remote

import com.smktech.livareo.data.db.CacheDao
import com.smktech.livareo.data.db.GeocodeCacheEntity
import com.smktech.livareo.domain.model.GeocodeQuality
import com.smktech.livareo.domain.model.LatLng
import com.smktech.livareo.domain.parsing.FrenchText
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import kotlinx.serialization.Serializable
import kotlinx.serialization.json.Json
import kotlinx.serialization.json.JsonElement
import kotlinx.serialization.json.JsonObject
import kotlinx.serialization.json.double
import kotlinx.serialization.json.doubleOrNull
import kotlinx.serialization.json.jsonArray
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.jsonPrimitive
import okhttp3.HttpUrl.Companion.toHttpUrl
import okhttp3.OkHttpClient
import okhttp3.Request
import java.io.IOException
import java.util.concurrent.TimeUnit

@Serializable
data class GeocodeCandidate(
    val label: String,
    val houseNumber: String? = null,
    val street: String? = null,
    val postcode: String? = null,
    val city: String? = null,
    val lat: Double,
    val lng: Double,
    val score: Double,
    /** housenumber, street, locality, municipality… */
    val type: String,
    val provider: String,
)

/** Verdict sur une recherche : jamais de correction silencieuse d'une adresse ambiguë. */
data class GeocodeVerdict(
    val candidates: List<GeocodeCandidate>,
    /** Candidat utilisable sans confirmation (adresse unique, numéro vérifié, score élevé). */
    val confident: GeocodeCandidate?,
    val ambiguous: Boolean,
    val numberVerified: Boolean,
    val message: String?,
) {
    val quality: GeocodeQuality
        get() = when {
            confident != null -> GeocodeQuality.VALIDATED
            candidates.isEmpty() -> GeocodeQuality.FAILED
            else -> GeocodeQuality.APPROXIMATE
        }
}

interface Geocoder {
    val name: String
    suspend fun search(query: String, near: LatLng? = null, limit: Int = 6): List<GeocodeCandidate>
    suspend fun reverse(point: LatLng): GeocodeCandidate?
}

/**
 * Géoplateforme IGN (https://data.geopf.fr/geocodage/) : service officiel des adresses
 * françaises (Base Adresse Nationale), remplaçant des anciens points d'accès api-adresse.data.gouv.fr.
 * Licence Ouverte Etalab 2.0 ; mise en cache autorisée.
 */
class IgnGeocoder(private val client: OkHttpClient, private val baseUrl: String, private val json: Json) : Geocoder {
    override val name = "IGN Géoplateforme"

    override suspend fun search(query: String, near: LatLng?, limit: Int): List<GeocodeCandidate> {
        val url = baseUrl.toHttpUrl().newBuilder().addPathSegment("search")
            .addQueryParameter("q", query.take(200))
            .addQueryParameter("limit", limit.toString())
            .addQueryParameter("index", "address")
            .addQueryParameter("autocomplete", "1")
            .apply { near?.let { addQueryParameter("lat", it.lat.toString()); addQueryParameter("lon", it.lng.toString()) } }
            .build()
        return parseFeatures(get(client, url.toString()), name, json)
    }

    override suspend fun reverse(point: LatLng): GeocodeCandidate? {
        val url = baseUrl.toHttpUrl().newBuilder().addPathSegment("reverse")
            .addQueryParameter("lat", point.lat.toString()).addQueryParameter("lon", point.lng.toString())
            .addQueryParameter("index", "address").addQueryParameter("limit", "1").build()
        return parseFeatures(get(client, url.toString()), name, json).firstOrNull()
    }

    companion object {
        fun parseFeatures(body: String, provider: String, json: Json): List<GeocodeCandidate> {
            val root = json.parseToJsonElement(body).jsonObject
            return root["features"]?.jsonArray.orEmpty().mapNotNull { f ->
                val o = f.jsonObject
                val coords = o["geometry"]?.jsonObject?.get("coordinates")?.jsonArray ?: return@mapNotNull null
                val p = o["properties"]?.jsonObject ?: return@mapNotNull null
                GeocodeCandidate(
                    label = p.str("label") ?: return@mapNotNull null,
                    houseNumber = p.str("housenumber"),
                    street = p.str("street") ?: p.str("name").takeIf { p.str("type") == "street" },
                    postcode = p.str("postcode"),
                    city = p.str("city"),
                    lat = coords[1].jsonPrimitive.double,
                    lng = coords[0].jsonPrimitive.double,
                    score = p["score"]?.jsonPrimitive?.doubleOrNull ?: 0.0,
                    type = p.str("type") ?: "unknown",
                    provider = provider,
                )
            }
        }
    }
}

/** Fournisseur international optionnel : Photon (données OpenStreetMap). Usage modéré. */
class PhotonGeocoder(private val client: OkHttpClient, private val json: Json) : Geocoder {
    override val name = "Photon (OpenStreetMap)"
    override suspend fun search(query: String, near: LatLng?, limit: Int): List<GeocodeCandidate> {
        val url = "https://photon.komoot.io/api/".toHttpUrl().newBuilder()
            .addQueryParameter("q", query.take(200)).addQueryParameter("limit", limit.toString())
            .apply { near?.let { addQueryParameter("lat", it.lat.toString()); addQueryParameter("lon", it.lng.toString()) } }
            .build()
        return parse(get(client, url.toString()))
    }

    override suspend fun reverse(point: LatLng): GeocodeCandidate? {
        val url = "https://photon.komoot.io/reverse".toHttpUrl().newBuilder()
            .addQueryParameter("lat", point.lat.toString()).addQueryParameter("lon", point.lng.toString()).build()
        return parse(get(client, url.toString())).firstOrNull()
    }

    private fun parse(body: String): List<GeocodeCandidate> =
        json.parseToJsonElement(body).jsonObject["features"]?.jsonArray.orEmpty().mapNotNull { f ->
            val o = f.jsonObject
            val c = o["geometry"]?.jsonObject?.get("coordinates")?.jsonArray ?: return@mapNotNull null
            val p = o["properties"]?.jsonObject ?: return@mapNotNull null
            val number = p.str("housenumber")
            val street = p.str("street") ?: p.str("name")
            val label = listOfNotNull(listOfNotNull(number, street).joinToString(" ").ifBlank { null }, p.str("postcode"), p.str("city"), p.str("country")).joinToString(", ")
            GeocodeCandidate(label, number, street, p.str("postcode"), p.str("city"), c[1].jsonPrimitive.double, c[0].jsonPrimitive.double,
                if (number != null) 0.8 else 0.5, if (number != null) "housenumber" else "street", name)
        }
}

private fun JsonObject.str(key: String): String? = (this[key] as? JsonElement)?.let {
    runCatching { it.jsonPrimitive.content }.getOrNull()?.takeIf { s -> s.isNotBlank() && s != "null" }
}

internal fun get(client: OkHttpClient, url: String): String {
    val req = Request.Builder().url(url).header("Accept", "application/json").build()
    client.newCall(req).execute().use { r ->
        if (!r.isSuccessful) throw IOException("HTTP ${r.code}")
        return r.body?.string() ?: throw IOException("Réponse vide")
    }
}

/** Service de géocodage avec cache local et règles de confirmation. */
class GeocodingService(
    private val primary: Geocoder,
    private val international: Geocoder?,
    private val cache: CacheDao,
    private val json: Json,
) {
    private val cacheTtlMs = TimeUnit.DAYS.toMillis(30)

    suspend fun search(query: String, near: LatLng? = null, useInternational: Boolean = false): List<GeocodeCandidate> {
        val q = query.trim().replace(Regex("\\s+"), " ")
        if (q.length < 3) return emptyList()
        val key = "${if (useInternational) "intl" else "fr"}|${FrenchText.canonical(q)}"
        cache.geocode(key, System.currentTimeMillis() - cacheTtlMs)?.let { cached ->
            return runCatching { json.decodeFromString<List<GeocodeCandidate>>(cached.json) }.getOrDefault(emptyList())
        }
        val geocoder = if (useInternational && international != null) international else primary
        val result = withContext(Dispatchers.IO) { geocoder.search(q, near) }
        cache.putGeocode(GeocodeCacheEntity(key, json.encodeToString(result)))
        return result
    }

    suspend fun reverse(point: LatLng): GeocodeCandidate? = withContext(Dispatchers.IO) { primary.reverse(point) }

    suspend fun verify(query: String, near: LatLng? = null, useInternational: Boolean = false): GeocodeVerdict =
        evaluate(query, search(query, near, useInternational))

    companion object {
        /**
         * Règles : le meilleur candidat n'est retenu automatiquement que s'il est de type numéro,
         * avec le même numéro que la saisie, un score ≥ 0,8 et sans concurrent proche.
         */
        fun evaluate(query: String, candidates: List<GeocodeCandidate>): GeocodeVerdict {
            if (candidates.isEmpty()) return GeocodeVerdict(emptyList(), null, false, false, "Adresse introuvable : vérifiez l'orthographe ou placez le point sur la carte.")
            val top = candidates.first()
            val requestedNumber = Regex("^\\s*(\\d{1,4})\\s*(bis|ter|quater)?", RegexOption.IGNORE_CASE).find(query)
                ?.let { (it.groupValues[1] + " " + it.groupValues[2]).trim().lowercase() }
            val topNumber = top.houseNumber?.lowercase()?.replace(Regex("\\s+"), " ")?.trim()
            val numberVerified = requestedNumber == null || (top.type == "housenumber" && topNumber == requestedNumber)
            val competitor = candidates.drop(1).firstOrNull {
                top.score - it.score < 0.05 && FrenchText.canonical(it.label) != FrenchText.canonical(top.label) &&
                    (it.postcode != top.postcode || it.street != top.street)
            }
            val ambiguous = competitor != null
            val confident = top.takeIf { numberVerified && !ambiguous && top.score >= 0.8 && (top.type == "housenumber" || requestedNumber == null) }
            val message = when {
                confident != null -> null
                ambiguous -> "Plusieurs adresses correspondent : choisissez la bonne."
                !numberVerified && requestedNumber != null -> "Le numéro $requestedNumber n'a pas été trouvé dans cette voie : confirmez ou corrigez."
                top.score < 0.8 -> "Correspondance incertaine : confirmez l'adresse proposée."
                else -> "Adresse incomplète : précisez le numéro ou la ville."
            }
            return GeocodeVerdict(candidates, confident, ambiguous, numberVerified, message)
        }
    }
}

fun defaultHttpClient(): OkHttpClient = OkHttpClient.Builder()
    .connectTimeout(10, TimeUnit.SECONDS)
    .readTimeout(30, TimeUnit.SECONDS)
    .retryOnConnectionFailure(true)
    .addInterceptor { chain ->
        chain.proceed(chain.request().newBuilder().header("User-Agent", "Livareo-Android/1.0 (SMKTECH)").build())
    }
    .build()
