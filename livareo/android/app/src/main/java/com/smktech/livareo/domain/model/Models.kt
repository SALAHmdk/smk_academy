package com.smktech.livareo.domain.model

import kotlinx.serialization.Serializable

/** Statuts de livraison (§15). Les libellés français sont dans [label]. */
@Serializable
enum class StopStatus(val label: String, val isFinal: Boolean, val isFailure: Boolean) {
    PENDING("À livrer", false, false),
    IN_PROGRESS("En cours", false, false),
    DELIVERED("Livré", true, false),
    ABSENT("Client absent", true, true),
    WRONG_ADDRESS("Adresse incorrecte", true, true),
    REFUSED("Livraison refusée", true, true),
    NO_ACCESS("Accès impossible", true, true),
    POSTPONED("Livraison reportée", true, true),
    RETURN_DEPOT("Retour dépôt", true, true),
    CANCELLED("Annulé", true, false);

    /** Une nouvelle tentative a du sens pour ces échecs. */
    val retryable: Boolean get() = this in setOf(ABSENT, NO_ACCESS, POSTPONED)

    companion object {
        val failures = entries.filter { it.isFailure }
    }
}

@Serializable
enum class Priority(val label: String, val weight: Int) {
    NORMAL("Normale", 0),
    HIGH("Élevée", 1),
    URGENT("Urgente", 2),
}

/** Contraintes de position dans la tournée (« à livrer en premier / en dernier »). */
@Serializable
enum class SequenceConstraint(val label: String) {
    NONE("Aucune"),
    FIRST("À livrer en premier"),
    LAST("À livrer en dernier"),
}

/** Types de créneau horaire (§6). Les heures sont stockées en minutes depuis minuit. */
@Serializable
enum class TimeWindowKind(val label: String) {
    NONE("Aucun créneau"),
    BEFORE("Avant une heure"),
    AFTER("Après une heure"),
    BETWEEN("Entre deux heures"),
    APPOINTMENT("Rendez-vous à heure fixe"),
}

@Serializable
enum class StopType(val label: String) { DELIVERY("Livraison"), PICKUP("Enlèvement") }

@Serializable
enum class OptimizationMode(val label: String, val description: String) {
    FASTEST("Le plus rapide", "Minimise la durée totale de la tournée."),
    SHORTEST("Le plus court", "Minimise les kilomètres parcourus."),
    ECONOMIC("Économique", "Compromis carburant et temps de travail."),
    DEADLINES("Priorité aux délais", "Respecte d'abord les heures limites et les urgences."),
    BALANCED("Équilibré", "Compromis entre durée, distance et priorités."),
    MANUAL("Ordre manuel", "Conserve votre ordre ; seuls les horaires sont recalculés."),
}

@Serializable
enum class TourStatus(val label: String) {
    DRAFT("Brouillon"),
    PLANNED("Planifiée"),
    IN_PROGRESS("En cours"),
    PAUSED("En pause"),
    COMPLETED("Terminée"),
}

@Serializable
enum class StartMode(val label: String) { GPS("Ma position GPS"), ADDRESS("Adresse"), DEPOT("Dépôt enregistré") }

@Serializable
enum class EndMode(val label: String) {
    RETURN_TO_START("Retour au point de départ"),
    CUSTOM_ADDRESS("Adresse de fin"),
    LAST_STOP("Terminer à la dernière livraison"),
}

/** Fiabilité des coordonnées d'un arrêt. */
@Serializable
enum class GeocodeQuality(val label: String) {
    VALIDATED("Adresse vérifiée"),
    APPROXIMATE("Position approximative"),
    MANUAL_PIN("Position placée à la main"),
    PENDING("À valider (hors connexion)"),
    FAILED("Adresse introuvable"),
}

@Serializable
enum class VehicleZone(val label: String) {
    NONE("Non définie"), FRONT("Avant"), REAR("Arrière"), LEFT("Gauche"), RIGHT("Droite"),
    SHELF("Étagère"), BIN("Bac"), COMPARTMENT("Compartiment"),
}

/** Niveau de risque horaire d'un arrêt (§6) : orange = à risque, rouge = en retard. */
enum class DeadlineRisk(val label: String) { NONE("Dans les temps"), AT_RISK("Échéance proche"), LATE("En retard") }

data class LatLng(val lat: Double, val lng: Double)

/** Créneau horaire d'un arrêt, en minutes depuis minuit le jour de la tournée. */
data class TimeWindow(
    val kind: TimeWindowKind = TimeWindowKind.NONE,
    val startMin: Int? = null,
    val endMin: Int? = null,
    /** true = contrainte obligatoire ; false = préférence. Un rendez-vous est toujours obligatoire. */
    val hard: Boolean = true,
) {
    /** Bornes effectives [début, fin] en minutes ; null si non bornées. */
    val effectiveStart: Int?
        get() = when (kind) {
            TimeWindowKind.AFTER, TimeWindowKind.BETWEEN -> startMin
            TimeWindowKind.APPOINTMENT -> startMin
            else -> null
        }
    val effectiveEnd: Int?
        get() = when (kind) {
            TimeWindowKind.BEFORE, TimeWindowKind.BETWEEN -> endMin
            // Rendez-vous : tolérance de 10 minutes par défaut si aucune fin n'est saisie.
            TimeWindowKind.APPOINTMENT -> endMin ?: startMin?.plus(10)
            else -> null
        }
    val isHard: Boolean get() = kind == TimeWindowKind.APPOINTMENT || hard

    fun describe(): String = when (kind) {
        TimeWindowKind.NONE -> ""
        TimeWindowKind.BEFORE -> "Avant ${fmt(endMin)}"
        TimeWindowKind.AFTER -> "Après ${fmt(startMin)}"
        TimeWindowKind.BETWEEN -> "Entre ${fmt(startMin)} et ${fmt(endMin)}"
        TimeWindowKind.APPOINTMENT -> "Rendez-vous à ${fmt(startMin)}"
    } + if (kind != TimeWindowKind.NONE && !isHard) " (souhaité)" else ""

    companion object {
        fun fmt(min: Int?): String = if (min == null) "--:--" else "%02dh%02d".format(min / 60 % 24, min % 60)
        fun parseHm(text: String): Int? {
            val m = Regex("""^\s*(\d{1,2})\s*[hH:]\s*(\d{0,2})\s*$""").find(text) ?: return null
            val h = m.groupValues[1].toInt()
            val mm = m.groupValues[2].ifEmpty { "0" }.toInt()
            return if (h in 0..23 && mm in 0..59) h * 60 + mm else null
        }
    }
}
