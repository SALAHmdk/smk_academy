package com.smktech.livareo.domain.parsing

import com.smktech.livareo.domain.model.Priority
import com.smktech.livareo.domain.model.SequenceConstraint
import com.smktech.livareo.domain.model.TimeWindowKind
import java.text.Normalizer

/** Brouillon d'arrêt extrait d'une dictée ou d'une photo, toujours soumis à validation. */
data class StopDraft(
    val customerName: String? = null,
    val houseNumber: String? = null,
    val street: String? = null,
    val postcode: String? = null,
    val city: String? = null,
    val windowKind: TimeWindowKind = TimeWindowKind.NONE,
    val windowStartMin: Int? = null,
    val windowEndMin: Int? = null,
    val windowHard: Boolean = true,
    val priority: Priority = Priority.NORMAL,
    val sequence: SequenceConstraint = SequenceConstraint.NONE,
    val parcelCount: Int? = null,
    val building: String? = null,
    val floor: String? = null,
    val apartment: String? = null,
    val accessCode: String? = null,
    val instructions: String? = null,
    val phone: String? = null,
    val parcelRef: String? = null,
    /** Champs dont la lecture est douteuse (caractères OCR incertains, éléments manquants). */
    val uncertainties: List<String> = emptyList(),
) {
    /** Adresse à géocoder, telle que reconnue (jamais complétée par invention). */
    val addressQuery: String
        get() = listOfNotNull(
            listOfNotNull(houseNumber, street).joinToString(" ").ifBlank { null },
            listOfNotNull(postcode, city).joinToString(" ").ifBlank { null },
        ).joinToString(", ")

    val isUncertain: Boolean get() = uncertainties.isNotEmpty()
}

sealed interface VoiceCommand {
    data class AddStop(val draft: StopDraft) : VoiceCommand
    data class AddNote(val note: String, val draft: StopDraft) : VoiceCommand
    data object NextDelivery : VoiceCommand
    data object RemainingCount : VoiceCommand
    data object RepeatAddress : VoiceCommand
    data object PauseTour : VoiceCommand
    data object ResumeTour : VoiceCommand
    data object Reoptimize : VoiceCommand
    data class Unknown(val text: String) : VoiceCommand
}

/**
 * Analyse locale (sans réseau) des commandes vocales en français.
 * Exemple : « Ajoute 25 rue de la République à Montreuil, livraison avant 11 heures, deux colis. »
 */
object VoiceCommandParser {

    fun parse(input: String): VoiceCommand {
        val text = FrenchText.replaceNumberWords(Normalizer.normalize(input.trim(), Normalizer.Form.NFC))
        val plain = plainOf(text)
        return when {
            Regex("\\b(prochaine livraison|prochain arret|prochaine adresse|ou dois je aller)\\b").containsMatchIn(plain) -> VoiceCommand.NextDelivery
            Regex("\\bcombien\\b.*\\b(reste|restent|restant|restantes)\\b").containsMatchIn(plain) -> VoiceCommand.RemainingCount
            Regex("\\b(repete|repeter|redis|redire)\\b").containsMatchIn(plain) -> VoiceCommand.RepeatAddress
            Regex("\\b(reoptimise|reoptimiser|reoptimisation|recalcule|recalculer)\\b").containsMatchIn(plain) -> VoiceCommand.Reoptimize
            Regex("\\b(reprends|reprendre|reprise)\\b.*\\btournee\\b").containsMatchIn(plain) -> VoiceCommand.ResumeTour
            Regex("\\b(mets?|mettre)\\b.*\\bpause\\b|\\bpause\\b.*\\btournee\\b").containsMatchIn(plain) -> VoiceCommand.PauseTour
            Regex("^(ajoute|ajouter)?\\s*(une )?note\\b").containsMatchIn(plain) -> {
                val start = Regex("\\bnote\\b[ ,:]*").find(plain)!!.range.last + 1
                val note = text.substring(start).trim().trimEnd('.')
                VoiceCommand.AddNote(note, parseDetails(note, plainOf(note), StopDraft()))
            }
            else -> {
                val draft = parseStop(text)
                // Sans numéro, code postal, ville ni type de voie, ce n'est pas une adresse (« bonjour »).
                val looksLikeStreet = draft.street?.let { st -> FrenchText.canonical(st).split(" ").any { it in FrenchText.STREET_TYPES } } == true
                if (draft.houseNumber == null && draft.postcode == null && draft.city == null && !looksLikeStreet) VoiceCommand.Unknown(input)
                else VoiceCommand.AddStop(draft)
            }
        }
    }

    /** Minuscule sans accents, même longueur que [text] (indices partagés). */
    private fun plainOf(text: String): String = buildString(text.length) {
        for (c in text) append(FrenchText.stripAccents(c.toString()).firstOrNull()?.lowercaseChar() ?: c.lowercaseChar())
    }

    private val COMMAND_PREFIX = Regex("^(ajoute[rz]?|nouvelle (adresse|livraison)|nouvel arret|livraison|livrer)( une livraison)?( au| a| :)?\\s*")
    private val DETAIL_KEYWORDS = Regex(
        "\\b(livraison|avant|apres|a partir de|entre|urgent|urgente|prioritaire|important|colis|paquets?|cartons?|" +
            "note|batiment|bat|etage|code|digicode|appartement|appart|apt|rendez vous|rendez-vous|rdv|en premier|en dernier|" +
            "telephone|tel|si possible|de preference)\\b",
    )

    fun parseStop(text: String): StopDraft {
        val plain = plainOf(text)
        val prefix = COMMAND_PREFIX.find(plain)?.range?.last?.plus(1) ?: 0
        // L'adresse s'arrête au premier mot-clé de détail (hors chiffres de rue).
        val firstKeyword = DETAIL_KEYWORDS.findAll(plain, prefix).firstOrNull { it.range.first > prefix }?.range?.first ?: text.length
        val addressPart = text.substring(prefix, firstKeyword).trim().trim(',', '.', ' ')
        val details = text.substring(firstKeyword)
        var draft = parseAddress(addressPart)
        draft = parseDetails(details, plain.substring(firstKeyword), draft)
        val missing = buildList {
            if (draft.houseNumber == null) add("numéro de rue non entendu")
            if (draft.street == null) add("nom de rue non reconnu")
            if (draft.city == null && draft.postcode == null) add("ville non précisée")
        }
        return draft.copy(uncertainties = draft.uncertainties + missing)
    }

    private val NUMBER_RE = Regex("^(\\d{1,4})\\s*(bis|ter|quater|[a-d](?=\\s))?\\s*,?\\s*", RegexOption.IGNORE_CASE)
    private val POSTCODE_RE = Regex("\\b(\\d{2})\\s?(\\d{3})\\b")

    fun parseAddress(raw: String): StopDraft {
        var rest = raw.trim()
        var number: String? = null
        NUMBER_RE.find(rest)?.let { m ->
            number = m.groupValues[1] + (m.groupValues[2].takeIf { it.isNotBlank() }?.let { " ${it.lowercase()}" } ?: "")
            rest = rest.substring(m.range.last + 1)
        }
        var postcode: String? = null
        POSTCODE_RE.find(rest)?.let { m ->
            postcode = m.groupValues[1] + m.groupValues[2]
            rest = rest.removeRange(m.range).trim()
        }
        var city: String? = null
        // Ville après « à » / « a » / virgule finale.
        val plainRest = plainOf(rest)
        val cityMatch = Regex("\\s(a|au|aux|sur|dans)\\s+(?!la\\s|le\\s|l')").findAll(plainRest).lastOrNull()
            ?: Regex(",\\s*").findAll(plainRest).lastOrNull()
        if (cityMatch != null) {
            val c = rest.substring(cityMatch.range.last + 1).trim().trim(',', '.')
            if (c.isNotBlank() && c.split(" ").size <= 5) {
                city = c.split(" ").joinToString(" ") { w -> w.replaceFirstChar { it.uppercase() } }
                rest = rest.substring(0, cityMatch.range.first)
            }
        }
        val street = rest.trim().trim(',', '.').ifBlank { null }
        return StopDraft(houseNumber = number, street = street?.replaceFirstChar { it.uppercase() }, postcode = postcode, city = city)
    }

    private fun parseTime(h: String, m: String?, tail: String?): Int? {
        val hour = h.toIntOrNull() ?: return null
        var min = m?.takeIf { it.isNotBlank() }?.toIntOrNull() ?: 0
        if (tail?.contains("demi") == true) min = 30
        if (tail?.contains("quart") == true) min = 15
        return if (hour in 0..23 && min in 0..59) hour * 60 + min else null
    }

    private const val TIME = "(midi|minuit|(\\d{1,2})\\s*(?:heures?|h|:)?\\s*(\\d{2})?(\\s+et (demie|quart))?)"

    private fun timeOf(groupWhole: String, h: String, m: String, tail: String): Int? = when (groupWhole.trim()) {
        "midi" -> 720
        "minuit" -> 0
        else -> parseTime(h, m, tail)
    }

    fun parseDetails(original: String, plain: String, base: StopDraft): StopDraft {
        var d = base
        Regex("\\bentre $TIME et $TIME").find(plain)?.let { m ->
            val g = m.groupValues
            val s = timeOf(g[1], g[2], g[3], g[4]); val e = timeOf(g[6], g[7], g[8], g[9])
            if (s != null && e != null) d = d.copy(windowKind = TimeWindowKind.BETWEEN, windowStartMin = s, windowEndMin = e)
        } ?: Regex("\\b(rendez vous|rendez-vous|rdv)( a)? $TIME").find(plain)?.let { m ->
            val g = m.groupValues
            timeOf(g[3], g[4], g[5], g[6])?.let { d = d.copy(windowKind = TimeWindowKind.APPOINTMENT, windowStartMin = it, windowHard = true) }
        } ?: run {
            val before = Regex("\\bavant $TIME").find(plain)
            val after = Regex("\\b(apres|a partir de) $TIME").find(plain)
            val b = before?.groupValues?.let { timeOf(it[1], it[2], it[3], it[4]) }
            val a = after?.groupValues?.let { timeOf(it[2], it[3], it[4], it[5]) }
            d = when {
                a != null && b != null -> d.copy(windowKind = TimeWindowKind.BETWEEN, windowStartMin = a, windowEndMin = b)
                b != null -> d.copy(windowKind = TimeWindowKind.BEFORE, windowEndMin = b)
                a != null -> d.copy(windowKind = TimeWindowKind.AFTER, windowStartMin = a)
                else -> d
            }
        }
        if (Regex("\\b(si possible|de preference|idealement|souhaite)\\b").containsMatchIn(plain) && d.windowKind != TimeWindowKind.APPOINTMENT) {
            d = d.copy(windowHard = false)
        }
        when {
            Regex("\\burgente?s?\\b").containsMatchIn(plain) -> d = d.copy(priority = Priority.URGENT)
            Regex("\\b(prioritaire|priorite elevee|haute priorite|important)\\b").containsMatchIn(plain) -> d = d.copy(priority = Priority.HIGH)
        }
        if (Regex("\\ben premier\\b").containsMatchIn(plain)) d = d.copy(sequence = SequenceConstraint.FIRST)
        if (Regex("\\ben dernier\\b").containsMatchIn(plain)) d = d.copy(sequence = SequenceConstraint.LAST)
        Regex("\\b(\\d{1,3})\\s*(colis|paquets?|cartons?)\\b").find(plain)?.let { d = d.copy(parcelCount = it.groupValues[1].toInt()) }
        Regex("\\b(batiment|bat)\\.?\\s+([a-z0-9]{1,4})\\b").find(plain)?.let {
            d = d.copy(building = original.substring(it.groups[2]!!.range).uppercase())
        }
        Regex("\\b(\\d{1,2})\\s*(e|eme|er|ere)?\\s+etage\\b").find(plain)?.let { d = d.copy(floor = it.groupValues[1]) }
            ?: Regex("\\b(rez de chaussee|rdc|premier|premiere|deuxieme|second|troisieme|quatrieme|cinquieme|sixieme|septieme|huitieme|neuvieme|dixieme)( etage)?\\b")
                .find(plain)?.let { m -> FrenchText.ordinal(m.groupValues[1])?.let { d = d.copy(floor = it.toString()) } }
        Regex("\\b(code|digicode)( d'acces| acces| porte)?\\s*:?\\s*([a-z0-9]{2,8})\\b").find(plain)?.let {
            d = d.copy(accessCode = original.substring(it.groups[3]!!.range).uppercase())
        }
        Regex("\\b(appartement|appart|apt)\\.?\\s*([a-z0-9]{1,5})\\b").find(plain)?.let {
            d = d.copy(apartment = original.substring(it.groups[2]!!.range).uppercase())
        }
        Regex("\\b(note|instructions?)\\s*:?\\s*(.+)$").find(plain)?.let {
            d = d.copy(instructions = original.substring(it.groups[2]!!.range).trim().trimEnd('.'))
        }
        return d
    }
}
