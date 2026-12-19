package com.smktech.livareo.data.repo

import android.content.Context
import androidx.room.withTransaction
import com.smktech.livareo.data.db.LivareoDatabase
import com.smktech.livareo.data.db.MatrixCacheEntity
import com.smktech.livareo.data.db.ParcelEntity
import com.smktech.livareo.data.db.ProofEntity
import com.smktech.livareo.data.db.StopEntity
import com.smktech.livareo.data.db.StopEventEntity
import com.smktech.livareo.data.db.SyncOpEntity
import com.smktech.livareo.data.db.TourEntity
import com.smktech.livareo.data.db.TourWithStops
import com.smktech.livareo.data.db.newId
import com.smktech.livareo.data.remote.OptimizerSelector
import com.smktech.livareo.data.remote.OsrmClient
import com.smktech.livareo.data.remote.VroomOptimizer
import com.smktech.livareo.data.sync.SyncWorker
import com.smktech.livareo.domain.model.DeadlineRisk
import com.smktech.livareo.domain.model.EndMode
import com.smktech.livareo.domain.model.GeocodeQuality
import com.smktech.livareo.domain.model.LatLng
import com.smktech.livareo.domain.model.OptimizationMode
import com.smktech.livareo.domain.model.StopStatus
import com.smktech.livareo.domain.model.StopType
import com.smktech.livareo.domain.model.TourStatus
import com.smktech.livareo.domain.optimization.BreakSpec
import com.smktech.livareo.domain.optimization.OptProblem
import com.smktech.livareo.domain.optimization.OptResult
import com.smktech.livareo.domain.optimization.OptStop
import com.smktech.livareo.domain.optimization.TravelMatrix
import com.smktech.livareo.domain.optimization.Unassigned
import com.smktech.livareo.domain.optimization.UnassignedReason
import com.smktech.livareo.domain.optimization.haversineMeters
import dagger.hilt.android.qualifiers.ApplicationContext
import kotlinx.coroutines.flow.Flow
import kotlinx.serialization.Serializable
import kotlinx.serialization.json.Json
import okhttp3.OkHttpClient
import java.io.File
import java.security.MessageDigest
import java.time.LocalDate
import java.util.concurrent.TimeUnit
import javax.inject.Inject
import javax.inject.Singleton

/** Proposition d'optimisation présentée avant validation (§5). */
data class OptimizationProposal(
    val tourId: String,
    val result: OptResult,
    val stopsById: Map<String, StopEntity>,
    /** Arrêts dont la position change d'au moins 3 rangs : changements importants à montrer. */
    val bigMoves: List<Pair<StopEntity, Pair<Int, Int>>>,
    val departureEpochMs: Long,
    val fromCurrentPosition: Boolean,
    val matrixSource: String,
    val fuelCostPerKm: Double?,
    val consumptionL100: Double?,
)

/** Arrêt pendant la tournée, enrichi de son heure estimée et de son risque horaire. */
data class LiveStop(val stop: StopEntity, val etaEpoch: Long?, val risk: DeadlineRisk, val minutesToDeadline: Long?)

@Serializable
private data class CachedMatrix(val size: Int, val durations: IntArray, val distances: IntArray, val approximate: Boolean, val provider: String)

@Singleton
class TourRepository @Inject constructor(
    @ApplicationContext private val context: Context,
    private val db: LivareoDatabase,
    private val settings: SettingsRepository,
    private val http: OkHttpClient,
    private val json: Json,
) {
    private val tours = db.tours()
    private val stops = db.stops()

    fun observeActiveTours() = tours.observeActiveTours()
    fun observeArchived() = tours.observeArchived()
    fun observeTemplates() = tours.observeTemplates()
    fun observeTour(id: String) = tours.observeTour(id)
    fun observeCurrentTour() = tours.observeCurrentTour()
    fun observeToday(): Flow<List<TourWithStops>> = tours.observeToursOfDay(LocalDate.now().toEpochDay())
    fun observeStop(id: String) = stops.observeStop(id)
    fun observeEvents(stopId: String) = db.events().observeForStop(stopId)
    fun observeRecentEvents() = db.events().observeRecent(300)
    fun observeProofs(stopId: String) = db.proofs().observeForStop(stopId)
    fun observeParcels(tourId: String) = db.parcels().observeForTour(tourId)
    fun observeStopParcels(stopId: String) = db.parcels().observeForStop(stopId)
    fun observePlaces() = db.places().observeAll()
    fun observePendingSync() = db.sync().observeCount()
    suspend fun getTour(id: String) = tours.getTour(id)
    suspend fun getStop(id: String) = stops.get(id)
    suspend fun toursBetween(from: LocalDate, to: LocalDate) = tours.toursBetween(from.toEpochDay(), to.toEpochDay())

    // ------------------------------------------------------------------ Tournées

    suspend fun saveTour(tour: TourEntity): String {
        tours.upsert(tour.copy(updatedAt = System.currentTimeMillis()))
        enqueue("tour", tour.id, "upsert", json.encodeToString(TourEntity.serializer(), tour))
        return tour.id
    }

    suspend fun deleteTour(id: String) {
        val t = tours.getTour(id) ?: return
        t.stops.forEach { s -> deleteProofFiles(s.id) }
        tours.delete(id)
        enqueue("tour", id, "delete", "{}")
    }

    suspend fun setArchived(id: String, archived: Boolean) {
        val t = tours.getTourEntity(id) ?: return
        saveTour(t.copy(archived = archived))
    }

    /** Duplique une tournée ou crée une tournée depuis un modèle : statuts et preuves réinitialisés. */
    suspend fun duplicate(id: String, asTemplate: Boolean = false, date: LocalDate = LocalDate.now(), name: String? = null): String {
        val src = tours.getTour(id) ?: error("Tournée introuvable")
        val newTourId = newId()
        db.withTransaction {
            tours.upsert(
                src.tour.copy(
                    id = newTourId, name = name ?: (src.tour.name + if (asTemplate) " (modèle)" else " (copie)"),
                    isTemplate = asTemplate, dateEpochDay = date.toEpochDay(), status = TourStatus.DRAFT, archived = false,
                    startedAt = null, completedAt = null, pausedAt = null, measuredDistanceM = 0.0,
                    createdAt = System.currentTimeMillis(), updatedAt = System.currentTimeMillis(),
                ),
            )
            stops.upsertAll(src.ordered.filter { it.status != StopStatus.CANCELLED }.map {
                it.copy(
                    id = newId(), tourId = newTourId, status = StopStatus.PENDING, statusReason = null, attempt = 1,
                    completedAt = null, etaEpoch = null, unassignedReason = null, pairedStopId = null,
                    createdAt = System.currentTimeMillis(), updatedAt = System.currentTimeMillis(),
                )
            })
        }
        tours.getTour(newTourId)?.let { syncTour(it) }
        return newTourId
    }

    suspend fun setStatus(id: String, status: TourStatus) {
        val t = tours.getTourEntity(id) ?: return
        val now = System.currentTimeMillis()
        saveTour(
            t.copy(
                status = status,
                startedAt = if (status == TourStatus.IN_PROGRESS) t.startedAt ?: now else t.startedAt,
                pausedAt = if (status == TourStatus.PAUSED) now else null,
                completedAt = if (status == TourStatus.COMPLETED) now else t.completedAt,
            ),
        )
    }

    suspend fun addMeasuredDistance(tourId: String, meters: Double) {
        val t = tours.getTourEntity(tourId) ?: return
        tours.upsert(t.copy(measuredDistanceM = t.measuredDistanceM + meters))
    }

    // ------------------------------------------------------------------ Arrêts

    suspend fun saveStop(stop: StopEntity, eventNote: String? = null): String {
        val existing = stops.get(stop.id)
        val toSave = if (existing == null) {
            stop.copy(
                entryIndex = stops.maxEntryIndex(stop.tourId) + 1,
                sequence = stops.maxSequence(stop.tourId) + 1,
            )
        } else stop.copy(updatedAt = System.currentTimeMillis())
        stops.upsert(toSave)
        if (!toSave.parcelRef.isNullOrBlank() && db.parcels().find(toSave.tourId, toSave.parcelRef.trim()) == null) {
            db.parcels().upsert(ParcelEntity(stopId = toSave.id, tourId = toSave.tourId, barcode = toSave.parcelRef.trim()))
        }
        db.events().insert(StopEventEntity(stopId = toSave.id, tourId = toSave.tourId, type = if (existing == null) "CREATED" else "EDITED", note = eventNote))
        enqueue("stop", toSave.id, "upsert", json.encodeToString(StopEntity.serializer(), toSave))
        touchTour(stop.tourId)
        return toSave.id
    }

    suspend fun saveStops(list: List<StopEntity>, note: String) {
        if (list.isEmpty()) return
        val tourId = list.first().tourId
        var entry = stops.maxEntryIndex(tourId) + 1
        var seq = stops.maxSequence(tourId) + 1
        val prepared = list.map { it.copy(entryIndex = entry++, sequence = seq++) }
        db.withTransaction {
            stops.upsertAll(prepared)
            prepared.forEach { s ->
                db.events().insert(StopEventEntity(stopId = s.id, tourId = tourId, type = "CREATED", note = note))
                if (!s.parcelRef.isNullOrBlank()) db.parcels().upsert(ParcelEntity(stopId = s.id, tourId = tourId, barcode = s.parcelRef.trim()))
            }
        }
        prepared.forEach { enqueue("stop", it.id, "upsert", json.encodeToString(StopEntity.serializer(), it)) }
        touchTour(tourId)
    }

    suspend fun deleteStop(id: String) {
        val s = stops.get(id) ?: return
        deleteProofFiles(id)
        stops.delete(id)
        enqueue("stop", id, "delete", "{}")
        touchTour(s.tourId)
    }

    /** Change le statut en conservant l'historique ; un statut erroné peut être corrigé. */
    suspend fun updateStopStatus(id: String, status: StopStatus, reason: String? = null) {
        val s = stops.get(id) ?: return
        val updated = s.copy(
            status = status, statusReason = reason,
            completedAt = if (status.isFinal) System.currentTimeMillis() else null,
            updatedAt = System.currentTimeMillis(),
        )
        stops.upsert(updated)
        db.events().insert(StopEventEntity(stopId = id, tourId = s.tourId, type = "STATUS", fromValue = s.status.name, toValue = status.name, note = reason))
        enqueue("stop", id, "upsert", json.encodeToString(StopEntity.serializer(), updated))
        // Fin de tournée automatique quand tous les arrêts sont traités.
        val t = tours.getTour(s.tourId) ?: return
        if (t.tour.status == TourStatus.IN_PROGRESS && t.stops.all { it.status.isFinal }) setStatus(t.tour.id, TourStatus.COMPLETED)
        else if (t.tour.status == TourStatus.PLANNED || t.tour.status == TourStatus.DRAFT) setStatus(t.tour.id, TourStatus.IN_PROGRESS)
    }

    /** Nouvelle tentative après échec : l'arrêt repasse « à livrer » en fin de tournée. */
    suspend fun retryStop(id: String) {
        val s = stops.get(id) ?: return
        val updated = s.copy(status = StopStatus.PENDING, attempt = s.attempt + 1, sequence = stops.maxSequence(s.tourId) + 1, completedAt = null)
        stops.upsert(updated)
        db.events().insert(StopEventEntity(stopId = id, tourId = s.tourId, type = "RETRY", fromValue = s.status.name, toValue = "PENDING", note = "Tentative ${updated.attempt}"))
        enqueue("stop", id, "upsert", json.encodeToString(StopEntity.serializer(), updated))
    }

    suspend fun reorder(tourId: String, orderedIds: List<String>) {
        val current = stops.stopsOf(tourId).associateBy { it.id }
        val updated = orderedIds.mapIndexedNotNull { i, id -> current[id]?.copy(sequence = i) }
        stops.updateAll(updated)
        tours.getTourEntity(tourId)?.let { tours.upsert(it.copy(optimizationMode = OptimizationMode.MANUAL, updatedAt = System.currentTimeMillis())) }
        enqueue("tour", tourId, "reorder", json.encodeToString(orderedIds))
    }

    suspend fun toggleLock(stopId: String) {
        val s = stops.get(stopId) ?: return
        saveStop(s.copy(locked = !s.locked), if (s.locked) "Déverrouillé" else "Verrouillé à sa position")
    }

    // ------------------------------------------------------------------ Colis, preuves

    suspend fun addParcel(stopId: String, barcode: String, format: String?): ParcelEntity {
        val s = stops.get(stopId) ?: error("Arrêt introuvable")
        val p = ParcelEntity(stopId = stopId, tourId = s.tourId, barcode = barcode.trim(), format = format)
        db.parcels().upsert(p)
        db.events().insert(StopEventEntity(stopId = stopId, tourId = s.tourId, type = "PARCEL", toValue = barcode))
        return p
    }

    suspend fun findParcel(tourId: String?, barcode: String): ParcelEntity? =
        if (tourId != null) db.parcels().find(tourId, barcode.trim()) else db.parcels().findAny(barcode.trim())

    suspend fun markParcelLoaded(parcel: ParcelEntity, loaded: Boolean = true) =
        db.parcels().upsert(parcel.copy(loaded = loaded, loadedAt = if (loaded) System.currentTimeMillis() else null))

    suspend fun markParcelDeliveredScan(parcel: ParcelEntity) = db.parcels().upsert(parcel.copy(deliveredScan = true))

    suspend fun deleteParcel(id: String) = db.parcels().delete(id)

    suspend fun saveProof(proof: ProofEntity) {
        db.proofs().upsert(proof)
        val s = stops.get(proof.stopId) ?: return
        db.events().insert(StopEventEntity(stopId = s.id, tourId = s.tourId, type = "PROOF", note = proof.recipientName))
        enqueue("proof", proof.id, "upsert", json.encodeToString(ProofEntity.serializer(), proof.copy(signaturePath = null, photoPath = null)))
    }

    private suspend fun deleteProofFiles(stopId: String) {
        db.proofs().all().filter { it.stopId == stopId }.forEach { p ->
            p.signaturePath?.let { File(it).delete() }
            p.photoPath?.let { File(it).delete() }
        }
    }

    // ------------------------------------------------------------------ Optimisation

    /**
     * Prépare une optimisation. Pendant une tournée, seuls les arrêts restants sont traités,
     * depuis la position réelle ; les livraisons terminées et les arrêts verrouillés sont conservés.
     */
    suspend fun prepareOptimization(tourId: String, mode: OptimizationMode, currentPosition: LatLng?): OptimizationProposal {
        val tw = tours.getTour(tourId) ?: error("Tournée introuvable")
        val tour = tw.tour
        val s = settings.current()
        val live = tour.isActive && currentPosition != null
        val start: LatLng = (if (live || tour.startMode == com.smktech.livareo.domain.model.StartMode.GPS) currentPosition else tour.start)
            ?: tour.start ?: currentPosition
            ?: error("Point de départ inconnu : activez la localisation ou saisissez une adresse de départ.")
        val pending = tw.ordered.filter { !it.status.isFinal }
        val noCoords = pending.filter { it.position == null }
        val routable = pending.filter { it.position != null }
        val end = tour.end
        val points = buildList { add(start); routable.forEach { add(it.position!!) }; if (end != null) add(end) }
        val matrix = loadMatrix(tourId, points, s.osrmUrl, s.osrmMaxTable)

        val departure = if (live) System.currentTimeMillis() else tour.departureEpochMs
        val depMinute = java.time.Instant.ofEpochMilli(departure).atZone(java.time.ZoneId.systemDefault()).let { it.hour * 60 + it.minute }
        fun rel(min: Int?) = min?.let { (it - depMinute) * 60 }
        val pickupIds = routable.filter { it.type == StopType.PICKUP }.map { it.id }.toSet()
        val opt = routable.mapIndexed { i, st ->
            val w = st.window
            OptStop(
                id = st.id, matrixIndex = i + 1, serviceSec = st.serviceMin * 60,
                windowStart = rel(w.effectiveStart)?.coerceAtLeast(0), windowEnd = rel(w.effectiveEnd), hardWindow = w.isHard,
                priority = st.priority, sequence = st.sequenceConstraint, locked = st.locked,
                demand = st.parcelCount, isPickup = st.type == StopType.PICKUP,
                mustFollow = st.pairedStopId?.takeIf { it in pickupIds },
            )
        }
        val breaks = if (tour.breakEarliestMin != null && tour.breakDurationMin != null) {
            listOf(BreakSpec(rel(tour.breakEarliestMin)!!.coerceAtLeast(0), rel(tour.breakLatestMin ?: tour.breakEarliestMin + 60)!!.coerceAtLeast(0), tour.breakDurationMin * 60))
        } else emptyList()
        val capacity = tour.capacity ?: s.capacityParcels.takeIf { s.capacityEnabled }
        val problem = OptProblem(
            matrix = matrix, startIndex = 0, endIndex = if (end != null) points.lastIndex else null,
            stops = opt, mode = mode, capacity = capacity, breaks = breaks,
            timeLimitMs = when { opt.size > 200 -> 6_000; opt.size > 100 -> 4_000; else -> 2_500 },
            costPerKm = s.fuelCostPerKm ?: 0.15, costPerHour = s.hourlyCost ?: 20.0,
            departureMinuteOfDay = depMinute,
        )
        val vroom = s.vroomUrl.takeIf { it.isNotBlank() && s.optimizer != OptimizerChoice.LOCAL }?.let { VroomOptimizer(http, it, json) }
        var result = if (s.optimizer == OptimizerChoice.LOCAL) OptimizerSelector().optimize(problem, null) else OptimizerSelector().optimize(problem, vroom)
        result = result.copy(unassigned = noCoords.map { Unassigned(it.id, UnassignedReason.NO_COORDINATES, it.geocodeQuality.label) } + result.unassigned)
        val byId = tw.stops.associateBy { it.id }
        val oldRank = routable.withIndex().associate { it.value.id to it.index }
        val bigMoves = result.orderedIds.mapIndexedNotNull { newIdx, id ->
            val old = oldRank[id] ?: return@mapIndexedNotNull null
            if (kotlin.math.abs(old - newIdx) >= 3) byId.getValue(id) to (old + 1 to newIdx + 1) else null
        }
        return OptimizationProposal(tourId, result, byId, bigMoves, departure, live, matrix.provider, s.fuelCostPerKm, s.consumptionL100)
    }

    /** Applique une proposition validée : ordre, ETA, raisons des arrêts non planifiés, totaux. */
    suspend fun applyOptimization(p: OptimizationProposal) {
        val tw = tours.getTour(p.tourId) ?: return
        val timings = p.result.schedule.timings.associateBy { it.stopId }
        val unassigned = p.result.unassigned.associateBy { it.stopId }
        val done = tw.ordered.filter { it.status.isFinal }
        var seq = 0
        val updated = mutableListOf<StopEntity>()
        done.forEach { updated += it.copy(sequence = seq++) }
        p.result.orderedIds.forEach { id ->
            val st = p.stopsById.getValue(id)
            updated += st.copy(sequence = seq++, etaEpoch = timings[id]?.let { p.departureEpochMs + it.arrival * 1000L }, unassignedReason = null)
        }
        tw.ordered.filter { it.id in unassigned }.forEach { st ->
            val u = unassigned.getValue(st.id)
            updated += st.copy(sequence = seq++, etaEpoch = null, unassignedReason = "${u.reason.label} — ${u.detail} ${u.reason.suggestion}")
        }
        stops.updateAll(updated)
        val sch = p.result.schedule
        val geometry = runCatching {
            val s = settings.current()
            val coords = buildList {
                (if (p.fromCurrentPosition) null else tw.tour.start)?.let { add(it) }
                p.result.orderedIds.mapNotNull { p.stopsById[it]?.position }.forEach { add(it) }
                tw.tour.end?.let { add(it) }
            }
            if (p.result.approximate) null else OsrmClient(http, s.osrmUrl, json, s.osrmMaxTable).routeGeometry(coords).joinToString("|")
        }.getOrNull()
        saveTour(
            tw.tour.copy(
                status = if (tw.tour.status == TourStatus.DRAFT) TourStatus.PLANNED else tw.tour.status,
                lastOptimizedAt = System.currentTimeMillis(), optimizationProvider = p.result.provider + " · " + p.matrixSource,
                approximate = p.result.approximate,
                plannedDistanceM = sch.totalDistance, plannedDrivingSec = sch.drivingSec, plannedServiceSec = sch.serviceSec,
                plannedEndEpoch = p.departureEpochMs + sch.endSec * 1000L,
                initialDistanceM = p.result.initialSchedule?.totalDistance, initialDurationSec = p.result.initialSchedule?.endSec,
                optimizedDurationSec = sch.endSec,
                routeGeometry = geometry,
            ),
        )
    }

    suspend fun setMode(tourId: String, mode: OptimizationMode) {
        tours.getTourEntity(tourId)?.let { saveTour(it.copy(optimizationMode = mode)) }
    }

    /**
     * Matrice routière : OSRM si joignable (mise en cache), sinon matrice en cache couvrant les points
     * (complétée à vol d'oiseau pour la position actuelle), sinon classement approximatif signalé.
     */
    private suspend fun loadMatrix(tourId: String, points: List<LatLng>, osrmUrl: String, maxTable: Int): TravelMatrix {
        val key = hash(points.joinToString(";") { "%.5f,%.5f".format(java.util.Locale.US, it.lat, it.lng) })
        db.cache().matrix(key)?.let { return decode(it.json) }
        val fresh = runCatching { OsrmClient(http, osrmUrl, json, maxTable).matrix(points) }.getOrNull()
        if (fresh != null) {
            db.cache().putMatrix(
                MatrixCacheEntity(key, tourId, fresh.provider, points.joinToString(";") { "${it.lat},${it.lng}" },
                    json.encodeToString(CachedMatrix.serializer(), CachedMatrix(fresh.size, fresh.durations, fresh.distances, fresh.approximate, fresh.provider))),
            )
            return fresh
        }
        // Hors connexion : réutiliser la dernière matrice de la tournée pour les points connus.
        db.cache().latestMatrixForTour(tourId)?.let { cached ->
            val m = decode(cached.json)
            val cachedPoints = cached.points.split(";").map { it.split(",").let { (a, b) -> LatLng(a.toDouble(), b.toDouble()) } }
            val mapping = points.map { p -> cachedPoints.indexOfFirst { haversineMeters(it, p) < 15 } }
            if (mapping.drop(1).all { it >= 0 }) {
                val n = points.size
                val dur = IntArray(n * n); val dist = IntArray(n * n)
                val approx = TravelMatrix.haversine(points)
                var anyApprox = false
                for (i in 0 until n) for (j in 0 until n) {
                    val a = mapping[i]; val b = mapping[j]
                    if (a >= 0 && b >= 0) { dur[i * n + j] = m.duration(a, b); dist[i * n + j] = m.distance(a, b) }
                    else { dur[i * n + j] = approx.duration(i, j); dist[i * n + j] = approx.distance(i, j); if (i != j) anyApprox = true }
                }
                return TravelMatrix(n, dur, dist, approximate = false, provider = if (anyApprox) "Matrice OSRM en cache (départ estimé à vol d'oiseau)" else "Matrice OSRM en cache")
            }
        }
        return TravelMatrix.haversine(points)
    }

    private fun decode(s: String): TravelMatrix = json.decodeFromString(CachedMatrix.serializer(), s).let {
        TravelMatrix(it.size, it.durations, it.distances, it.approximate, it.provider)
    }

    private fun hash(s: String): String = MessageDigest.getInstance("SHA-256").digest(s.toByteArray()).joinToString("") { "%02x".format(it) }

    // ------------------------------------------------------------------ Suivi en direct

    /** Heures estimées des arrêts restants à partir de maintenant (sans trafic temps réel). */
    fun liveSchedule(tw: TourWithStops, now: Long, alertMin: Int): List<LiveStop> {
        var t = now
        var prev: StopEntity? = null
        return tw.ordered.map { st ->
            if (st.status.isFinal) return@map LiveStop(st, null, DeadlineRisk.NONE, null)
            // Durée du trajet : écart entre ETA planifiés successifs si disponibles, sinon estimation à vol d'oiseau.
            val leg = when {
                prev?.etaEpoch != null && st.etaEpoch != null -> ((st.etaEpoch - prev!!.etaEpoch!!) - prev!!.serviceMin * 60_000L).coerceAtLeast(0)
                prev?.position != null && st.position != null ->
                    (haversineMeters(prev!!.position!!, st.position!!) * TravelMatrix.FALLBACK_DETOUR / (TravelMatrix.FALLBACK_SPEED_KMH / 3.6) * 1000).toLong()
                else -> 0L
            }
            t = if (prev == null) maxOf(now, st.etaEpoch ?: now) else t + leg
            val deadline = st.window.effectiveEnd?.let { min ->
                java.time.LocalDate.ofEpochDay(tw.tour.dateEpochDay).atStartOfDay(java.time.ZoneId.systemDefault()).toInstant().toEpochMilli() + min * 60_000L
            }
            val minutesLeft = deadline?.let { (it - t) / 60_000 }
            val risk = when {
                minutesLeft == null -> DeadlineRisk.NONE
                minutesLeft < 0 -> DeadlineRisk.LATE
                minutesLeft <= alertMin -> DeadlineRisk.AT_RISK
                else -> DeadlineRisk.NONE
            }
            val ws = st.window.effectiveStart?.let { min ->
                java.time.LocalDate.ofEpochDay(tw.tour.dateEpochDay).atStartOfDay(java.time.ZoneId.systemDefault()).toInstant().toEpochMilli() + min * 60_000L
            }
            val eta = t
            if (ws != null && t < ws) t = ws
            t += st.serviceMin * 60_000L
            prev = st
            LiveStop(st, eta, risk, minutesLeft)
        }
    }

    // ------------------------------------------------------------------ Lieux, données

    suspend fun savePlace(place: com.smktech.livareo.data.db.PlaceEntity) = db.places().upsert(place)
    suspend fun deletePlace(id: String) = db.places().delete(id)

    suspend fun geocodePending(): List<StopEntity> = stops.pendingGeocode()

    /** Applique la durée de conservation configurée (tournées terminées, preuves, caches). */
    suspend fun applyRetention(days: Int) {
        val before = System.currentTimeMillis() - TimeUnit.DAYS.toMillis(days.toLong())
        db.proofs().olderThan(before).forEach { p ->
            p.signaturePath?.let { File(it).delete() }; p.photoPath?.let { File(it).delete() }
            db.proofs().delete(p.id)
        }
        tours.deleteCompletedBefore(before)
        db.cache().purgeGeocode(before)
        db.cache().purgeMatrix(before)
    }

    /** Suppression complète des données locales (droit à l'effacement). */
    suspend fun wipeAll() {
        db.clearAllTables()
        File(context.filesDir, "proofs").deleteRecursively()
        File(context.cacheDir, "exports").deleteRecursively()
        File(context.cacheDir, "captures").deleteRecursively()
    }

    suspend fun exportAllJson(): String {
        val all = tours.allTours()
        val proofs = db.proofs().all()
        return json.encodeToString(
            kotlinx.serialization.json.JsonObject.serializer(),
            kotlinx.serialization.json.buildJsonObject {
                put("application", kotlinx.serialization.json.JsonPrimitive("Livaréo by SMKTECH"))
                put("exportedAt", kotlinx.serialization.json.JsonPrimitive(System.currentTimeMillis()))
                put("tours", json.encodeToJsonElement(kotlinx.serialization.builtins.ListSerializer(TourEntity.serializer()), all.map { it.tour }))
                put("stops", json.encodeToJsonElement(kotlinx.serialization.builtins.ListSerializer(StopEntity.serializer()), all.flatMap { it.stops }))
                put("proofs", json.encodeToJsonElement(kotlinx.serialization.builtins.ListSerializer(ProofEntity.serializer()), proofs))
            },
        )
    }

    private suspend fun touchTour(id: String) {
        tours.getTourEntity(id)?.let { tours.upsert(it.copy(updatedAt = System.currentTimeMillis())) }
    }

    private suspend fun syncTour(tw: TourWithStops) {
        enqueue("tour", tw.tour.id, "upsert", json.encodeToString(TourEntity.serializer(), tw.tour))
        tw.stops.forEach { enqueue("stop", it.id, "upsert", json.encodeToString(StopEntity.serializer(), it)) }
    }

    /** Ajoute à la file de synchronisation (uniquement si un compte serveur est configuré). */
    private suspend fun enqueue(type: String, id: String, op: String, payload: String) {
        val s = settings.current()
        if (s.backendUrl.isBlank() || s.accountEmail == null) return
        db.sync().enqueue(SyncOpEntity(entityType = type, entityId = id, op = op, payload = payload))
        SyncWorker.enqueue(context)
    }

    companion object {
        fun endLabel(t: TourEntity) = when (t.endMode) {
            EndMode.RETURN_TO_START -> "Retour au départ"
            EndMode.CUSTOM_ADDRESS -> t.endLabel ?: "Adresse de fin"
            EndMode.LAST_STOP -> "Dernière livraison"
        }
        fun isValidated(s: StopEntity) = s.geocodeQuality == GeocodeQuality.VALIDATED || s.geocodeQuality == GeocodeQuality.MANUAL_PIN
    }
}
