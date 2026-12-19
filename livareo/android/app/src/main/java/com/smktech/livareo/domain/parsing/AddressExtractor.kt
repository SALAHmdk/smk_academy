package com.smktech.livareo.domain.parsing

/** Adresse détectée dans un texte OCR, avec le texte source et ses doutes. */
data class ExtractedAddress(
    val draft: StopDraft,
    val sourceLines: List<String>,
    /** true si le bloc est identifié comme expéditeur (à ne pas livrer). */
    val isSender: Boolean,
    /** 0..1 : confiance dans la structure détectée. */
    val confidence: Double,
)

/**
 * Repère une ou plusieurs adresses françaises dans du texte (étiquettes, bons, listes, captures).
 * Ne complète jamais une information absente : les manques et caractères douteux sont signalés.
 */
object AddressExtractor {
    private val POSTCODE_CITY = Regex("""(?u)\b((?:F[- ]?)?[0-9OoIlSB]{2}\s?[0-9OoIlSB]{3})\s+([A-Za-zÀ-ÿ][A-Za-zÀ-ÿ' \-]{1,40}?)(?:\s+CEDEX(?:\s*\d{1,2})?)?\s*(?:FRANCE)?\s*$""", RegexOption.IGNORE_CASE)
    private val STREET_LINE = Regex(
        """^\s*(\d{1,4}\s*(?:bis|ter|quater|[A-D])?\b[\s,]*)?(""" +
            FrenchText.STREET_TYPES.joinToString("|") +
            """)\.?\s+.+""",
        RegexOption.IGNORE_CASE,
    )
    private val SENDER = Regex("""(?u)(?<![\p{L}])(exp[ée]diteur|exp\.|from|de\s*:|retour\s*:|return|sender|émetteur)(?![\p{L}])""", RegexOption.IGNORE_CASE)
    private val RECIPIENT = Regex("""(?u)(?<![\p{L}])(destinataire|dest\.|to\s*:|à\s*:|livrer\s+à|ship\s+to|deliver\s+to|adresse de livraison)(?![\p{L}])""", RegexOption.IGNORE_CASE)
    private val PHONE = Regex("""(?:\+33\s?|0)[1-9](?:[\s.\-]?\d{2}){4}""")
    private val TRACKING = Regex("""\b([A-Z]{2}\d{9}[A-Z]{2}|\d{10,22}|[A-Z0-9]{12,20})\b""")
    private val NOISE = Regex("""(?u)^(tel|tél|téléphone|phone|poids|weight|colis|date|ref|réf|n°|no\.?)\b""", RegexOption.IGNORE_CASE)

    fun extract(text: String): List<ExtractedAddress> {
        val lines = text.lines().map { it.trim() }.filter { it.isNotEmpty() }
        val results = mutableListOf<ExtractedAddress>()
        var section: Boolean? = null // true = expéditeur, false = destinataire, null = inconnu
        val sectionAt = BooleanArray(lines.size)
        val sectionKnown = BooleanArray(lines.size)
        lines.forEachIndexed { i, l ->
            if (SENDER.containsMatchIn(l)) section = true
            if (RECIPIENT.containsMatchIn(l)) section = false
            section?.let { sectionAt[i] = it; sectionKnown[i] = true }
        }
        val used = HashSet<Int>()
        for (i in lines.indices) {
            val m = POSTCODE_CITY.find(lines[i]) ?: continue
            if (i in used) continue
            // « 42 bis avenue… » n'est pas un code postal : au moins 3 vrais chiffres, et pas une ligne de voie commençant par le numéro.
            if (m.groupValues[1].count { it.isDigit() } < 3) continue
            if (m.range.first == 0 && STREET_LINE.containsMatchIn(FrenchText.stripAccents(lines[i]))) continue
            val uncertainties = mutableListOf<String>()
            val rawPostcode = m.groupValues[1].replace(Regex("^F[- ]?", RegexOption.IGNORE_CASE), "").replace(" ", "")
            val postcode = fixDigits(rawPostcode)
            if (postcode != rawPostcode) uncertainties += "code postal relu : « $rawPostcode » interprété « $postcode »"
            if (!isPlausiblePostcode(postcode)) uncertainties += "code postal inhabituel : $postcode"
            val city = m.groupValues[2].trim().trim('-', ' ')
            // Ligne de voie : sur la même ligne avant le code postal, sinon dans les 3 lignes précédentes.
            val before = lines[i].substring(0, m.range.first).trim().trim(',')
            var streetLineIdx = -1
            var streetText: String? = before.takeIf { STREET_LINE.containsMatchIn(FrenchText.stripAccents(it)) }
            if (streetText == null) {
                for (k in (i - 1) downTo maxOf(0, i - 3)) {
                    if (k in used) break
                    if (STREET_LINE.containsMatchIn(FrenchText.stripAccents(lines[k]))) { streetText = lines[k]; streetLineIdx = k; break }
                }
            }
            var number: String? = null
            var street: String? = null
            streetText?.let { st ->
                val parsed = VoiceCommandParser.parseAddress(st)
                number = parsed.houseNumber
                street = parsed.street
                if (st.any { it == '|' || it == '¦' }) uncertainties += "caractères illisibles dans la voie"
            }
            if (number == null) uncertainties += "numéro de rue absent"
            if (street == null) uncertainties += "voie non détectée"
            // Nom : ligne au-dessus de la voie (hors en-têtes et numéros).
            val nameIdx = (if (streetLineIdx >= 0) streetLineIdx else i) - 1
            val name = lines.getOrNull(nameIdx)?.takeIf { l ->
                nameIdx !in used && !SENDER.containsMatchIn(l) && !RECIPIENT.containsMatchIn(l) && !NOISE.containsMatchIn(l) &&
                    !POSTCODE_CITY.containsMatchIn(l) && !STREET_LINE.containsMatchIn(FrenchText.stripAccents(l)) && l.count { it.isDigit() } < 4 && l.length in 2..60
            }
            // Complément d'adresse éventuel entre la voie et le code postal.
            val complement = if (streetLineIdx >= 0 && i - streetLineIdx == 2) lines[streetLineIdx + 1] else null
            val block = listOfNotNull(name, streetText.takeIf { streetLineIdx >= 0 }, complement, lines[i])
            val zoneStart = if (name != null) nameIdx else if (streetLineIdx >= 0) streetLineIdx else i
            val isSender = sectionKnown[zoneStart] && sectionAt[zoneStart] || (zoneStart > 0 && SENDER.containsMatchIn(lines[zoneStart - 1]))
            val phone = (maxOf(0, zoneStart)..minOf(lines.lastIndex, i + 2)).firstNotNullOfOrNull { PHONE.find(lines[it])?.value }
            val ref = lines.firstNotNullOfOrNull { l -> TRACKING.find(l)?.value?.takeIf { v -> v.any { it.isDigit() } && v != postcode } }
            used += zoneStart..i
            var confidence = 0.4
            if (street != null) confidence += 0.25
            if (number != null) confidence += 0.15
            if (name != null) confidence += 0.1
            if (uncertainties.isEmpty()) confidence += 0.1
            results += ExtractedAddress(
                StopDraft(
                    customerName = name, houseNumber = number, street = street, postcode = postcode,
                    city = city.split(" ").joinToString(" ") { w -> w.lowercase().replaceFirstChar { it.uppercase() } },
                    phone = phone, parcelRef = ref,
                    instructions = complement,
                    uncertainties = uncertainties,
                ),
                block, isSender, confidence.coerceAtMost(1.0),
            )
        }
        return results
    }

    /** Corrige les confusions OCR courantes dans un champ numérique (O→0, I/l→1, S→5, B→8). */
    fun fixDigits(s: String): String = s.map {
        when (it) { 'O', 'o' -> '0'; 'I', 'l' -> '1'; 'S' -> '5'; 'B' -> '8'; else -> it }
    }.joinToString("")

    fun isPlausiblePostcode(p: String): Boolean {
        if (!Regex("^\\d{5}$").matches(p)) return false
        val dep = p.take(2).toInt()
        return dep in 1..95 || p.startsWith("97") || p.startsWith("98") || p.startsWith("20")
    }
}
