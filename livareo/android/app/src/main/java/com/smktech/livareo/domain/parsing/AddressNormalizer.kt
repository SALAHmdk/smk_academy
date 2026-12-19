package com.smktech.livareo.domain.parsing

/**
 * Prépare une adresse saisie, dictée ou lue sur une étiquette pour les services de géocodage.
 *
 * Les géocodeurs échouent surtout à cause de mentions qui ne font pas partie de l'adresse
 * postale (« Bât. B, 3e étage, appt 12 », « CEDEX », numéro de téléphone, nom de résidence)
 * et des abréviations (« av. », « bd », « r. »). [variants] renvoie des requêtes de plus en plus
 * nettoyées, de la plus fidèle à la plus permissive, sans jamais inventer d'information.
 */
object AddressNormalizer {

    private val ABBREVIATIONS = linkedMapOf(
        "av" to "avenue", "ave" to "avenue", "bd" to "boulevard", "bld" to "boulevard", "blvd" to "boulevard",
        "r" to "rue", "pl" to "place", "che" to "chemin", "chem" to "chemin", "rte" to "route", "imp" to "impasse",
        "all" to "allée", "fg" to "faubourg", "fbg" to "faubourg", "sq" to "square", "crs" to "cours",
        "qu" to "quai", "pte" to "porte", "res" to "résidence", "lot" to "lotissement", "hlm" to "HLM",
        "st" to "saint", "ste" to "sainte", "gal" to "général", "mal" to "maréchal", "pdt" to "président",
        "lt" to "lieutenant", "cdt" to "commandant", "dr" to "docteur", "pr" to "professeur",
    )

    /** Mentions complémentaires à retirer : bâtiment, escalier, étage, porte, appartement, boîte… */
    private const val WB = "(?<![\\p{L}\\d])" // début de mot, accents compris (identique JVM / Android)
    private const val WE = "(?![\\p{L}\\d])"  // fin de mot
    private val COMPLEMENT = Regex(
        "(?iu)$WB(?:(?:b[aâ]t(?:iment)?|esc(?:alier)?|[ée]tage|[ée]tg|appt?|appartement|apt|log(?:ement)?|" +
            "bo[iî]te\\s+aux\\s+lettres|digicode|code\\s+porte|interphone|c/o)$WE\\.?\\s*[:n°#]*\\s*(?:[\\p{L}\\d-]{1,6}$WE)?|" +
            "porte\\s*n?°?\\s*\\d+$WE)",
    )
    private val FLOOR = Regex("(?iu)$WB\\d{1,2}\\s*(?:e|er|ème|eme|è)\\s*[ée]tage$WE|$WB(?:rdc|rez[- ]de[- ]chauss[ée]e)$WE")
    private val CEDEX = Regex("(?iu)\\bcedex(?:\\s*\\d{1,2})?\\b")
    private val POSTBOX = Regex("(?iu)\\b(?:bp|cs|tsa)\\s*\\d+\\b")
    private val PHONE = Regex("(?:\\+33\\s?|0)[1-9](?:[\\s.-]?\\d{2}){4}")
    private val COUNTRY = Regex("(?iu)[,\\s]+france\\s*$")
    private val LEADING_NUMBER = Regex("^\\s*(\\d{1,4})\\s*(bis|ter|quater|[a-d])?\\b[\\s,]*", RegexOption.IGNORE_CASE)
    private val POSTCODE = Regex("\\b(\\d{5})\\b")

    /** Nettoyage léger : espaces, ponctuation, retours à la ligne. */
    fun tidy(raw: String): String = raw
        .replace('\n', ',').replace('\r', ' ').replace('\t', ' ')
        .replace(Regex("[;|/]+"), ",")
        .replace(Regex("\\s*,\\s*"), ", ")
        .replace(Regex("(,\\s*)+"), ", ")
        .replace(Regex("\\s+"), " ")
        .trim(' ', ',', '.', '-')

    /** Développe les abréviations courantes de voies et de titres. */
    fun expandAbbreviations(text: String): String =
        text.split(' ').joinToString(" ") { word ->
            val core = word.trimEnd('.', ',')
            val suffix = word.substring(core.length).replace(".", "")
            ABBREVIATIONS[core.lowercase()]?.let { it + suffix } ?: word
        }

    /** Retire ce qui n'est pas une adresse postale (complément, cedex, téléphone, pays). */
    fun stripNoise(text: String): String {
        var s = PHONE.replace(text, " ")
        s = FLOOR.replace(s, " ")
        s = CEDEX.replace(s, " ")
        s = POSTBOX.replace(s, " ")
        s = COMPLEMENT.replace(s, " ")
        s = COUNTRY.replace(s, "")
        // Lignes de résidence sans numéro (« Résidence Les Lilas, 12 rue… ») : on garde la ligne qui porte le numéro.
        val parts = tidy(s).split(", ").filter { it.isNotBlank() }
        val withNumber = parts.indexOfFirst { LEADING_NUMBER.containsMatchIn(it) && !POSTCODE.matches(it.trim()) }
        val kept = if (withNumber > 0 && parts.take(withNumber).none { POSTCODE.containsMatchIn(it) }) parts.drop(withNumber) else parts
        return tidy(kept.joinToString(", "))
    }

    /** Numéro demandé (« 12 », « 12 bis »), en minuscules, ou null. */
    fun requestedNumber(query: String): String? =
        LEADING_NUMBER.find(query)?.let { (it.groupValues[1] + " " + it.groupValues[2]).trim().lowercase() }

    /** Code postal présent dans la saisie, s'il y en a un. */
    fun postcode(query: String): String? = POSTCODE.findAll(query).map { it.groupValues[1] }.lastOrNull()

    /**
     * Requêtes à essayer dans l'ordre. La première est la saisie (nettoyée), la dernière
     * retire le numéro pour retrouver au moins la voie : le résultat sera alors signalé
     * comme « voie seulement » et demandera une confirmation.
     */
    fun variants(raw: String): List<String> {
        val original = tidy(raw)
        val cleaned = stripNoise(original)
        val expanded = expandAbbreviations(cleaned)
        val accentless = FrenchText.stripAccents(expanded)
        val withoutNumber = LEADING_NUMBER.replace(expanded, "").trim(' ', ',')
        return listOf(original, cleaned, expanded, accentless, withoutNumber)
            .map { it.trim() }
            .filter { it.length >= 3 }
            .distinctBy { it.lowercase() }
    }
}
