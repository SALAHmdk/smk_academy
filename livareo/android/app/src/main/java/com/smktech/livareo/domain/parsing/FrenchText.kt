package com.smktech.livareo.domain.parsing

import java.text.Normalizer

/** Outils de texte français : accents, nombres en toutes lettres, types de voie. */
object FrenchText {
    fun stripAccents(s: String): String =
        Normalizer.normalize(s, Normalizer.Form.NFD).replace(Regex("\\p{Mn}+"), "")

    /** Forme canonique pour comparer des adresses : minuscules, sans accents ni ponctuation. */
    fun canonical(s: String): String {
        var t = stripAccents(s).lowercase()
        t = t.replace(Regex("[^a-z0-9 ]"), " ")
        for ((abbr, full) in STREET_ABBREVIATIONS) t = t.replace(Regex("\\b$abbr\\b"), full)
        return t.replace(Regex("\\s+"), " ").trim()
    }

    private val UNITS = mapOf(
        "zero" to 0, "un" to 1, "une" to 1, "deux" to 2, "trois" to 3, "quatre" to 4, "cinq" to 5,
        "six" to 6, "sept" to 7, "huit" to 8, "neuf" to 9, "dix" to 10, "onze" to 11, "douze" to 12,
        "treize" to 13, "quatorze" to 14, "quinze" to 15, "seize" to 16, "vingt" to 20, "trente" to 30,
        "quarante" to 40, "cinquante" to 50, "soixante" to 60, "cent" to 100, "cents" to 100, "mille" to 1000,
    )

    private val ORDINALS = mapOf(
        "premier" to 1, "premiere" to 1, "rez de chaussee" to 0, "rdc" to 0, "deuxieme" to 2, "second" to 2,
        "seconde" to 2, "troisieme" to 3, "quatrieme" to 4, "cinquieme" to 5, "sixieme" to 6,
        "septieme" to 7, "huitieme" to 8, "neuvieme" to 9, "dixieme" to 10,
    )

    /** Convertit un nombre écrit en lettres (« quatre-vingt-douze ») ; null si non reconnu. */
    fun wordsToNumber(text: String): Int? {
        val words = stripAccents(text).lowercase().replace('-', ' ').split(Regex("\\s+")).filter { it.isNotBlank() && it != "et" }
        if (words.isEmpty()) return null
        var total = 0
        var current = 0
        for (w in words) {
            // « quatre-vingts », « deux cents » : pluriels acceptés.
            val v = UNITS[if (w == "vingts" || w == "cents") w.dropLast(1) else w] ?: return null
            when {
                v == 100 -> current = (if (current == 0) 1 else current) * 100
                v == 1000 -> { total += (if (current == 0) 1 else current) * 1000; current = 0 }
                v == 20 && current % 100 == 4 -> current = current - 4 + 80 // quatre-vingt
                else -> current += v
            }
        }
        return total + current
    }

    fun ordinal(word: String): Int? {
        val w = stripAccents(word).lowercase().trim()
        ORDINALS[w]?.let { return it }
        Regex("^(\\d+)\\s*(e|eme|er|ere)$").find(w)?.let { return it.groupValues[1].toInt() }
        return null
    }

    /**
     * Remplace dans une phrase les nombres en toutes lettres par des chiffres
     * (« deux colis » → « 2 colis », « onze heures trente » → « 11 heures 30 »).
     */
    fun replaceNumberWords(text: String): String {
        val tokens = text.split(" ")
        val out = StringBuilder()
        var i = 0
        while (i < tokens.size) {
            var bestLen = 0
            var bestVal = 0
            var j = i
            val buf = mutableListOf<String>()
            while (j < tokens.size && j - i < 5) {
                buf += tokens[j].trim(',', '.', ';')
                val joined = buf.joinToString(" ")
                val v = wordsToNumber(joined)
                if (v != null && !(buf.size == 1 && stripAccents(buf[0]).lowercase() in setOf("un", "une") && !isCountContext(tokens, j))) {
                    bestLen = buf.size; bestVal = v
                }
                // « et » au milieu d'un nombre (« vingt et un »)
                if (v == null && stripAccents(buf.last()).lowercase() != "et") break
                j++
            }
            if (bestLen > 0) {
                val trailing = tokens[i + bestLen - 1].takeLastWhile { it == ',' || it == '.' || it == ';' }
                out.append(bestVal).append(trailing).append(' ')
                i += bestLen
            } else {
                out.append(tokens[i]).append(' ')
                i++
            }
        }
        return out.toString().trim()
    }

    /** « un » / « une » ne sont des nombres que devant une unité (colis, heure…). */
    private fun isCountContext(tokens: List<String>, idx: Int): Boolean {
        val next = tokens.getOrNull(idx + 1)?.let { stripAccents(it).lowercase().trim(',', '.') } ?: return false
        return next.startsWith("colis") || next.startsWith("heure") || next.startsWith("paquet") || next.startsWith("carton")
    }

    private val STREET_ABBREVIATIONS = listOf(
        "av" to "avenue", "ave" to "avenue", "bd" to "boulevard", "bld" to "boulevard", "boul" to "boulevard",
        "pl" to "place", "rte" to "route", "che" to "chemin", "chem" to "chemin", "imp" to "impasse",
        "all" to "allee", "fbg" to "faubourg", "sq" to "square", "crs" to "cours", "qu" to "quai",
        "st" to "saint", "ste" to "sainte", "r" to "rue",
    )

    /** Types de voie reconnus (forme canonique, sans accent). */
    val STREET_TYPES = listOf(
        "rue", "avenue", "boulevard", "place", "route", "chemin", "impasse", "allee", "quai", "cours",
        "square", "faubourg", "passage", "voie", "sentier", "residence", "lotissement", "hameau",
        "lieu dit", "lieu-dit", "rond point", "esplanade", "promenade", "parvis", "cite", "villa", "mail",
        "av", "bd", "pl", "rte", "che", "imp", "all", "r", "zac", "za", "zi",
    )
}
