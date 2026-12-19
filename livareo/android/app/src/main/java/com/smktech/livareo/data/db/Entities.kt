package com.smktech.livareo.data.db

import androidx.room.Entity
import androidx.room.ForeignKey
import androidx.room.Index
import androidx.room.PrimaryKey
import com.smktech.livareo.domain.model.EndMode
import com.smktech.livareo.domain.model.GeocodeQuality
import com.smktech.livareo.domain.model.LatLng
import com.smktech.livareo.domain.model.OptimizationMode
import com.smktech.livareo.domain.model.Priority
import com.smktech.livareo.domain.model.SequenceConstraint
import com.smktech.livareo.domain.model.StartMode
import com.smktech.livareo.domain.model.StopStatus
import com.smktech.livareo.domain.model.StopType
import com.smktech.livareo.domain.model.TimeWindow
import com.smktech.livareo.domain.model.TimeWindowKind
import com.smktech.livareo.domain.model.TourStatus
import com.smktech.livareo.domain.model.VehicleZone
import kotlinx.serialization.Serializable
import java.time.Instant
import java.time.LocalDate
import java.time.ZoneId
import java.util.UUID

fun newId(): String = UUID.randomUUID().toString()

@Serializable
@Entity(tableName = "tours", indices = [Index("dateEpochDay"), Index("archived"), Index("isTemplate")])
data class TourEntity(
    @PrimaryKey val id: String = newId(),
    val name: String,
    val dateEpochDay: Long = LocalDate.now().toEpochDay(),
    /** Heure de départ, minutes depuis minuit. */
    val startTimeMin: Int = 8 * 60,
    val startMode: StartMode = StartMode.GPS,
    val startLabel: String? = null,
    val startLat: Double? = null,
    val startLng: Double? = null,
    val endMode: EndMode = EndMode.RETURN_TO_START,
    val endLabel: String? = null,
    val endLat: Double? = null,
    val endLng: Double? = null,
    val status: TourStatus = TourStatus.DRAFT,
    val optimizationMode: OptimizationMode = OptimizationMode.BALANCED,
    val isTemplate: Boolean = false,
    /** Jours de récurrence d'un modèle (ex. « 1,2,3,4,5 » pour lundi→vendredi). */
    val recurrenceDays: String? = null,
    val archived: Boolean = false,
    val breakEarliestMin: Int? = null,
    val breakLatestMin: Int? = null,
    val breakDurationMin: Int? = null,
    val capacity: Int? = null,
    // Résultats de la dernière optimisation (valeurs calculées, jamais inventées).
    val lastOptimizedAt: Long? = null,
    val optimizationProvider: String? = null,
    val approximate: Boolean = false,
    val plannedDistanceM: Int? = null,
    val plannedDrivingSec: Int? = null,
    val plannedServiceSec: Int? = null,
    val plannedEndEpoch: Long? = null,
    val initialDistanceM: Int? = null,
    val initialDurationSec: Int? = null,
    val optimizedDurationSec: Int? = null,
    val routeGeometry: String? = null,
    // Mesures réelles.
    val measuredDistanceM: Double = 0.0,
    val startedAt: Long? = null,
    val completedAt: Long? = null,
    val pausedAt: Long? = null,
    val createdAt: Long = System.currentTimeMillis(),
    val updatedAt: Long = System.currentTimeMillis(),
) {
    val date: LocalDate get() = LocalDate.ofEpochDay(dateEpochDay)
    val departureEpochMs: Long
        get() = date.atStartOfDay(ZoneId.systemDefault()).toInstant().toEpochMilli() + startTimeMin * 60_000L
    val start: LatLng? get() = if (startLat != null && startLng != null) LatLng(startLat, startLng) else null
    val end: LatLng?
        get() = when (endMode) {
            EndMode.RETURN_TO_START -> start
            EndMode.CUSTOM_ADDRESS -> if (endLat != null && endLng != null) LatLng(endLat, endLng) else null
            EndMode.LAST_STOP -> null
        }
    val isActive: Boolean get() = status == TourStatus.IN_PROGRESS || status == TourStatus.PAUSED
}

@Serializable
@Entity(
    tableName = "stops",
    foreignKeys = [ForeignKey(entity = TourEntity::class, parentColumns = ["id"], childColumns = ["tourId"], onDelete = ForeignKey.CASCADE)],
    indices = [Index("tourId"), Index("status"), Index(value = ["tourId", "sequence"])],
)
data class StopEntity(
    @PrimaryKey val id: String = newId(),
    val tourId: String,
    /** Ordre planifié (après optimisation ou réorganisation manuelle). */
    val sequence: Int = 0,
    /** Ordre de saisie : base de comparaison « avant optimisation ». */
    val entryIndex: Int = 0,
    val type: StopType = StopType.DELIVERY,
    val customerName: String? = null,
    val addressLine: String,
    val houseNumber: String? = null,
    val street: String? = null,
    val postcode: String? = null,
    val city: String? = null,
    val lat: Double? = null,
    val lng: Double? = null,
    val geocodeQuality: GeocodeQuality = GeocodeQuality.PENDING,
    val geocodeLabel: String? = null,
    /** Point d'accès personnalisé (portail, quai) utilisé pour la navigation. */
    val accessLat: Double? = null,
    val accessLng: Double? = null,
    val phone: String? = null,
    val accessCode: String? = null,
    val building: String? = null,
    val floor: String? = null,
    val apartment: String? = null,
    val instructions: String? = null,
    val parcelRef: String? = null,
    val parcelCount: Int = 1,
    val weightKg: Double? = null,
    val volumeL: Double? = null,
    val vehicleZone: VehicleZone = VehicleZone.NONE,
    val zoneDetail: String? = null,
    val serviceMin: Int = 3,
    val windowKind: TimeWindowKind = TimeWindowKind.NONE,
    val windowStartMin: Int? = null,
    val windowEndMin: Int? = null,
    val windowHard: Boolean = true,
    val priority: Priority = Priority.NORMAL,
    val sequenceConstraint: SequenceConstraint = SequenceConstraint.NONE,
    val locked: Boolean = false,
    val status: StopStatus = StopStatus.PENDING,
    val statusReason: String? = null,
    val attempt: Int = 1,
    /** Heure d'arrivée estimée par la dernière planification. */
    val etaEpoch: Long? = null,
    val unassignedReason: String? = null,
    val pairedStopId: String? = null,
    val notes: String? = null,
    val completedAt: Long? = null,
    val createdAt: Long = System.currentTimeMillis(),
    val updatedAt: Long = System.currentTimeMillis(),
) {
    val position: LatLng? get() = if (lat != null && lng != null) LatLng(lat, lng) else null
    val navigationTarget: LatLng? get() = if (accessLat != null && accessLng != null) LatLng(accessLat, accessLng) else position
    val window: TimeWindow get() = TimeWindow(windowKind, windowStartMin, windowEndMin, windowHard)
    val title: String get() = customerName?.takeIf { it.isNotBlank() } ?: addressLine
    val fullAddress: String
        get() = listOfNotNull(addressLine, listOfNotNull(postcode, city).joinToString(" ").ifBlank { null })
            .distinct().joinToString(", ")
    val accessDetails: String
        get() = listOfNotNull(
            building?.let { "Bât. $it" }, floor?.let { "Étage $it" }, apartment?.let { "Appt $it" },
        ).joinToString(" · ")
}

@Entity(
    tableName = "parcels",
    foreignKeys = [ForeignKey(entity = StopEntity::class, parentColumns = ["id"], childColumns = ["stopId"], onDelete = ForeignKey.CASCADE)],
    indices = [Index("stopId"), Index("tourId"), Index("barcode")],
)
data class ParcelEntity(
    @PrimaryKey val id: String = newId(),
    val stopId: String,
    val tourId: String,
    val barcode: String,
    val format: String? = null,
    val loaded: Boolean = false,
    val loadedAt: Long? = null,
    val deliveredScan: Boolean = false,
    val createdAt: Long = System.currentTimeMillis(),
)

@Entity(
    tableName = "stop_events",
    foreignKeys = [ForeignKey(entity = StopEntity::class, parentColumns = ["id"], childColumns = ["stopId"], onDelete = ForeignKey.CASCADE)],
    indices = [Index("stopId"), Index("tourId"), Index("timestamp")],
)
data class StopEventEntity(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val stopId: String,
    val tourId: String,
    val timestamp: Long = System.currentTimeMillis(),
    val type: String,
    val fromValue: String? = null,
    val toValue: String? = null,
    val note: String? = null,
)

@Serializable
@Entity(
    tableName = "proofs",
    foreignKeys = [ForeignKey(entity = StopEntity::class, parentColumns = ["id"], childColumns = ["stopId"], onDelete = ForeignKey.CASCADE)],
    indices = [Index("stopId")],
)
data class ProofEntity(
    @PrimaryKey val id: String = newId(),
    val stopId: String,
    val signaturePath: String? = null,
    val photoPath: String? = null,
    val recipientName: String? = null,
    val timestamp: Long = System.currentTimeMillis(),
    val lat: Double? = null,
    val lng: Double? = null,
    val comment: String? = null,
    val parcelsConfirmed: Int? = null,
    val uploaded: Boolean = false,
)

@Entity(tableName = "places")
data class PlaceEntity(
    @PrimaryKey val id: String = newId(),
    val label: String,
    val address: String,
    val lat: Double,
    val lng: Double,
    val isDepot: Boolean = true,
)

/** Matrice routière en cache : permet une réoptimisation hors connexion. */
@Entity(tableName = "matrix_cache", indices = [Index("tourId")])
data class MatrixCacheEntity(
    @PrimaryKey val key: String,
    val tourId: String,
    val provider: String,
    /** Coordonnées « lat,lng;… » dans l'ordre de la matrice. */
    val points: String,
    val json: String,
    val createdAt: Long = System.currentTimeMillis(),
)

@Entity(tableName = "geocode_cache")
data class GeocodeCacheEntity(
    @PrimaryKey val query: String,
    val json: String,
    val createdAt: Long = System.currentTimeMillis(),
)

/** File d'attente persistante des opérations à synchroniser (offline-first). */
@Entity(tableName = "sync_queue", indices = [Index("createdAt")])
data class SyncOpEntity(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val entityType: String,
    val entityId: String,
    val op: String,
    val payload: String,
    /** Identifiant idempotent : le serveur ignore une opération déjà reçue (pas de doublon). */
    val opId: String = newId(),
    val createdAt: Long = System.currentTimeMillis(),
    val attempts: Int = 0,
    val lastError: String? = null,
)

fun Long.toLocalTimeText(): String =
    java.time.format.DateTimeFormatter.ofPattern("HH'h'mm").withZone(ZoneId.systemDefault()).format(Instant.ofEpochMilli(this))
