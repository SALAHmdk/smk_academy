package com.smktech.livareo.domain.parsing

/** Élément comparé pour la détection de doublons. */
data class DuplicateCandidate(
    val id: String,
    val name: String?,
    val address: String,
    val parcelRef: String?,
)

enum class DuplicateKind(val label: String) {
    /** Même référence de colis : très probablement le même envoi saisi deux fois. */
    SAME_PARCEL("Même référence de colis"),
    /** Même adresse et même client, sans référence distincte : doublon probable. */
    PROBABLE("Doublon probable"),
    /** Même adresse mais colis différents : livraisons distinctes à regrouper, pas à supprimer. */
    SAME_ADDRESS("Même adresse, colis distincts"),
}

data class DuplicateGroup(val kind: DuplicateKind, val ids: List<String>)

/**
 * Signale les doublons potentiels sans jamais supprimer : plusieurs colis pour une même adresse
 * restent des livraisons distinctes (§4).
 */
object DuplicateDetector {
    fun detect(items: List<DuplicateCandidate>): List<DuplicateGroup> {
        val groups = mutableListOf<DuplicateGroup>()
        val refGroups = items.filter { !it.parcelRef.isNullOrBlank() }
            .groupBy { it.parcelRef!!.trim().uppercase() }
            .values.filter { it.size > 1 }
        refGroups.forEach { g -> groups += DuplicateGroup(DuplicateKind.SAME_PARCEL, g.map { it.id }) }
        val inRefGroup = refGroups.flatten().map { it.id }.toSet()
        items.filter { it.id !in inRefGroup }.groupBy { FrenchText.canonical(it.address) }
            .filterKeys { it.isNotBlank() }
            .values.filter { it.size > 1 }
            .forEach { sameAddress ->
                val byName = sameAddress.groupBy { FrenchText.canonical(it.name.orEmpty()) }
                val probable = byName.values.filter { g -> g.size > 1 && g.count { !it.parcelRef.isNullOrBlank() } <= 1 }
                probable.forEach { g -> groups += DuplicateGroup(DuplicateKind.PROBABLE, g.map { it.id }) }
                val probableIds = probable.flatten().map { it.id }.toSet()
                val rest = sameAddress.filter { it.id !in probableIds }
                if (rest.size > 1 || (rest.isNotEmpty() && probableIds.isNotEmpty())) {
                    groups += DuplicateGroup(DuplicateKind.SAME_ADDRESS, sameAddress.map { it.id })
                }
            }
        return groups
    }
}
