package com.smktech.livareo.data.files

import com.google.mlkit.nl.entityextraction.Entity
import com.google.mlkit.nl.entityextraction.EntityExtraction
import com.google.mlkit.nl.entityextraction.EntityExtractionParams
import com.google.mlkit.nl.entityextraction.EntityExtractor
import com.google.mlkit.nl.entityextraction.EntityExtractorOptions
import com.google.android.gms.tasks.Task
import com.smktech.livareo.domain.parsing.ExtractedAddress
import com.smktech.livareo.domain.parsing.FrenchText
import com.smktech.livareo.domain.parsing.StopDraft
import kotlinx.coroutines.suspendCancellableCoroutine
import kotlinx.coroutines.withTimeoutOrNull
import java.util.Locale
import javax.inject.Inject
import javax.inject.Singleton
import kotlin.coroutines.resume
import kotlin.coroutines.resumeWithException

/**
 * Reconnaissance IA des adresses dans un texte scanné (ML Kit Entity Extraction, modèle français).
 * Le modèle (quelques Mo) est téléchargé une fois depuis Google puis l'analyse se fait entièrement
 * sur le téléphone : le texte de la feuille n'est envoyé à aucun serveur.
 * Elle complète la lecture par règles ([com.smktech.livareo.domain.parsing.AddressExtractor]) pour les
 * feuilles mal structurées : adresse sur une seule ligne, tableau, nom et adresse mélangés.
 */
@Singleton
class AiAddressFinder @Inject constructor() {
    private val extractor: EntityExtractor by lazy {
        EntityExtraction.getClient(EntityExtractorOptions.Builder(EntityExtractorOptions.FRENCH).build())
    }

    /** Adresses trouvées par le modèle ; liste vide si le modèle est indisponible (hors connexion au premier usage). */
    suspend fun find(text: String): List<String> {
        if (text.isBlank()) return emptyList()
        return runCatching {
            withTimeoutOrNull(20_000) {
                extractor.downloadModelIfNeeded().await()
                val params = EntityExtractionParams.Builder(text)
                    .setEntityTypesFilter(setOf(Entity.TYPE_ADDRESS))
                    .setPreferredLocale(Locale.FRANCE)
                    .build()
                extractor.annotate(params).await()
                    .filter { a -> a.entities.any { it.type == Entity.TYPE_ADDRESS } }
                    .map { it.annotatedText.replace(Regex("\\s+"), " ").trim() }
                    .filter { it.length >= 8 }
                    .distinct()
            }.orEmpty()
        }.getOrDefault(emptyList())
    }

    companion object {
        private val NUMBER_STREET = Regex("""^(\d{1,4}\s*(?:bis|ter|quater|[a-dA-D])?)[\s,]+(.+)$""", RegexOption.IGNORE_CASE)
        private val POSTCODE_CITY = Regex("""[\s,]+(\d{5})\s+([\p{L}][\p{L}' \-]+?)\s*(?:cedex\s*\d*)?\s*(?:,?\s*france)?$""", RegexOption.IGNORE_CASE)

        /** Découpe une adresse en texte libre (« 12 av. de la République 94000 Créteil ») en brouillon d'arrêt. */
        fun draftFrom(span: String): StopDraft {
            var rest = span.trim().trimEnd(',', '.')
            var postcode: String? = null
            var city: String? = null
            POSTCODE_CITY.find(rest)?.let { m ->
                postcode = m.groupValues[1]; city = m.groupValues[2].trim()
                rest = rest.substring(0, m.range.first).trim().trimEnd(',')
            }
            val m = NUMBER_STREET.find(rest)
            return StopDraft(
                houseNumber = m?.groupValues?.get(1)?.replace(" ", ""),
                street = (m?.groupValues?.get(2) ?: rest).trim().ifBlank { null },
                postcode = postcode, city = city,
            )
        }

        /**
         * Ajoute aux adresses lues par règles celles que seule l'IA a trouvées (sans doublon).
         * Les adresses de l'IA sont marquées « détectée par IA » pour être vérifiées par le géocodage.
         */
        fun merge(byRules: List<ExtractedAddress>, byAi: List<String>): List<ExtractedAddress> {
            val known = byRules.map { FrenchText.canonical(it.draft.addressQuery) }
            val extra = byAi.filter { span ->
                val c = FrenchText.canonical(span)
                known.none { k -> k.isNotBlank() && (c.contains(k) || k.contains(c) || overlap(c, k) >= 0.7) }
            }.map { span ->
                ExtractedAddress(draftFrom(span).copy(uncertainties = listOf("Adresse détectée par IA : vérifiez-la")), listOf(span), isSender = false, confidence = 0.7)
            }
            return byRules + extra
        }

        private fun overlap(a: String, b: String): Double {
            val x = a.split(' ').filter { it.length > 1 }.toSet(); val y = b.split(' ').filter { it.length > 1 }.toSet()
            if (x.isEmpty() || y.isEmpty()) return 0.0
            return x.intersect(y).size.toDouble() / minOf(x.size, y.size)
        }
    }
}

private suspend fun <T> Task<T>.await(): T = suspendCancellableCoroutine { cont ->
    addOnSuccessListener { if (cont.isActive) cont.resume(it) }
    addOnFailureListener { if (cont.isActive) cont.resumeWithException(it) }
    addOnCanceledListener { cont.cancel() }
}
