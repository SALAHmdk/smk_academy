package com.smktech.livareo.domain.optimization

import com.smktech.livareo.domain.model.LatLng
import com.smktech.livareo.domain.model.OptimizationMode
import com.smktech.livareo.domain.model.Priority
import com.smktech.livareo.domain.model.SequenceConstraint
import kotlinx.serialization.Serializable
import kotlin.math.asin
import kotlin.math.cos
import kotlin.math.sin
import kotlin.math.sqrt

/**
 * Matrice de temps (secondes) et distances (mètres) entre points, éventuellement asymétrique
 * (sens uniques). [approximate] = calculée à vol d'oiseau, sans réseau routier.
 */
@Serializable
class TravelMatrix(
    val size: Int,
    val durations: IntArray,
    val distances: IntArray,
    val approximate: Boolean,
    val provider: String,
) {
    init {
        require(durations.size == size * size && distances.size == size * size) { "Matrice incohérente" }
    }

    fun duration(from: Int, to: Int): Int = durations[from * size + to]
    fun reachable(from: Int, to: Int): Boolean = durations[from * size + to] < UNREACHABLE_THRESHOLD
    fun distance(from: Int, to: Int): Int = distances[from * size + to]

    companion object {
        /** Vitesse moyenne urbaine et facteur de détour utilisés pour le repli à vol d'oiseau. */
        const val FALLBACK_SPEED_KMH = 30.0
        const val FALLBACK_DETOUR = 1.3
        const val UNREACHABLE_THRESHOLD = 5_000_000

        fun haversine(points: List<LatLng>): TravelMatrix {
            val n = points.size
            val dur = IntArray(n * n)
            val dist = IntArray(n * n)
            for (i in 0 until n) for (j in 0 until n) {
                if (i == j) continue
                val d = haversineMeters(points[i], points[j]) * FALLBACK_DETOUR
                dist[i * n + j] = d.toInt()
                dur[i * n + j] = (d / (FALLBACK_SPEED_KMH / 3.6)).toInt()
            }
            return TravelMatrix(n, dur, dist, approximate = true, provider = "Vol d'oiseau (approximatif)")
        }
    }
}

fun haversineMeters(a: LatLng, b: LatLng): Double {
    val r = 6_371_000.0
    val dLat = Math.toRadians(b.lat - a.lat)
    val dLng = Math.toRadians(b.lng - a.lng)
    val h = sin(dLat / 2).let { it * it } +
        cos(Math.toRadians(a.lat)) * cos(Math.toRadians(b.lat)) * sin(dLng / 2).let { it * it }
    return 2 * r * asin(sqrt(h.coerceIn(0.0, 1.0)))
}

/** Arrêt tel que vu par le moteur. Temps en secondes depuis le départ de la tournée. */
data class OptStop(
    val id: String,
    /** Indice du point dans la matrice. */
    val matrixIndex: Int,
    val serviceSec: Int,
    val windowStart: Int? = null,
    val windowEnd: Int? = null,
    val hardWindow: Boolean = true,
    val priority: Priority = Priority.NORMAL,
    val sequence: SequenceConstraint = SequenceConstraint.NONE,
    /** Arrêt verrouillé : il garde sa position actuelle dans [OptProblem.stops]. */
    val locked: Boolean = false,
    /** Quantité livrée (positive) ou enlevée (négative quand [isPickup]). */
    val demand: Int = 0,
    val isPickup: Boolean = false,
    /** Enlèvement qui doit précéder cette livraison (même colis). */
    val mustFollow: String? = null,
)

/** Pause du chauffeur : à commencer entre [earliestStart] et [latestStart] (secondes depuis le départ). */
data class BreakSpec(val earliestStart: Int, val latestStart: Int, val durationSec: Int)

data class OptProblem(
    val matrix: TravelMatrix,
    val startIndex: Int,
    /** null = la tournée se termine au dernier arrêt. */
    val endIndex: Int?,
    /** Arrêts dans l'ordre actuel (sert à l'ordre manuel, aux verrous et au calcul du gain). */
    val stops: List<OptStop>,
    val mode: OptimizationMode,
    val capacity: Int? = null,
    val breaks: List<BreakSpec> = emptyList(),
    val timeLimitMs: Long = 4_000,
    /** Coût carburant €/km et coût horaire €/h utilisés par le mode Économique (paramètres véhicule). */
    val costPerKm: Double = 0.15,
    val costPerHour: Double = 20.0,
    /** Heure de départ (minutes depuis minuit), pour formuler les messages en heures réelles. */
    val departureMinuteOfDay: Int = 0,
)

enum class UnassignedReason(val label: String, val suggestion: String) {
    NO_COORDINATES("Adresse non géolocalisée", "Validez l'adresse ou placez le point sur la carte."),
    NO_ROUTE("Aucun itinéraire routier", "Vérifiez la position du point (île, zone piétonne, erreur de géocodage)."),
    INVALID_WINDOW("Créneau incohérent", "Vérifiez que l'heure de début précède l'heure de fin."),
    WINDOW_UNREACHABLE(
        "Créneau impossible à atteindre",
        "Avancez l'heure de départ, élargissez le créneau ou rendez-le flexible.",
    ),
    WINDOW_CONFLICT(
        "Créneau incompatible avec les autres arrêts",
        "Élargissez un des créneaux, rendez-le flexible ou planifiez cet arrêt sur une autre tournée.",
    ),
    CAPACITY("Capacité du véhicule dépassée", "Augmentez la capacité, répartissez les colis ou prévoyez un second passage."),
    PRECEDENCE("Enlèvement associé introuvable", "Ajoutez l'enlèvement correspondant ou retirez le lien."),
}

data class Unassigned(val stopId: String, val reason: UnassignedReason, val detail: String)

/** Horaires d'un arrêt planifié (secondes depuis le départ). */
data class StopTiming(
    val stopId: String,
    val arrival: Int,
    val serviceStart: Int,
    val departure: Int,
    val waitSec: Int,
    /** Retard par rapport à la fin du créneau (0 si à l'heure). */
    val lateSec: Int,
    val legDistance: Int,
    val legDuration: Int,
)

data class Schedule(
    val timings: List<StopTiming>,
    val totalDistance: Int,
    val drivingSec: Int,
    val serviceSec: Int,
    val waitingSec: Int,
    val breakSec: Int,
    /** Instant de fin (retour inclus si une fin est imposée). */
    val endSec: Int,
    val hardViolations: Int,
    val hardLatenessSec: Int,
    val softLatenessSec: Int,
    val capacityViolation: Boolean,
    val precedenceViolations: Int,
    /** Début de la pause planifiée, s'il y en a une. */
    val breakStart: Int?,
)

data class OptResult(
    val orderedIds: List<String>,
    val unassigned: List<Unassigned>,
    val schedule: Schedule,
    /** Planning de l'ordre initial sur les mêmes arrêts, pour mesurer le gain réel. */
    val initialSchedule: Schedule?,
    val approximate: Boolean,
    val provider: String,
    val notes: List<String> = emptyList(),
    val elapsedMs: Long = 0,
)

/** Abstraction du moteur d'optimisation : local, VROOM auto-hébergé ou API externe. */
interface RouteOptimizer {
    val name: String
    /** Indique si ce moteur sait traiter toutes les contraintes du problème. */
    fun supports(problem: OptProblem): Boolean = true
    suspend fun optimize(problem: OptProblem): OptResult
}
