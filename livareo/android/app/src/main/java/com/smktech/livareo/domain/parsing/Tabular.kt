package com.smktech.livareo.domain.parsing

import java.io.ByteArrayOutputStream
import java.io.InputStream
import java.io.OutputStream
import java.util.zip.ZipEntry
import java.util.zip.ZipInputStream
import java.util.zip.ZipOutputStream
import javax.xml.parsers.SAXParserFactory
import org.xml.sax.Attributes
import org.xml.sax.helpers.DefaultHandler

/** Tableau importé : en-têtes + lignes (texte brut). */
data class Table(val headers: List<String>, val rows: List<List<String>>)

/** Lecteur CSV conforme RFC 4180 (guillemets, retours à la ligne), séparateur détecté. */
object CsvParser {
    fun detectDelimiter(sample: String): Char {
        val firstLine = sample.lineSequence().firstOrNull { it.isNotBlank() } ?: return ';'
        return listOf(';', ',', '\t', '|').maxBy { c -> firstLine.count { it == c } }
    }

    fun parse(text: String, delimiter: Char = detectDelimiter(text), hasHeader: Boolean = true): Table {
        val rows = mutableListOf<List<String>>()
        var field = StringBuilder()
        var row = mutableListOf<String>()
        var inQuotes = false
        var i = 0
        val s = text.removePrefix("\uFEFF")
        while (i < s.length) {
            val c = s[i]
            if (inQuotes) {
                if (c == '"') {
                    if (i + 1 < s.length && s[i + 1] == '"') { field.append('"'); i++ } else inQuotes = false
                } else field.append(c)
            } else when (c) {
                '"' -> inQuotes = true
                delimiter -> { row += field.toString().trim(); field = StringBuilder() }
                '\r' -> {}
                '\n' -> { row += field.toString().trim(); field = StringBuilder(); if (row.any { it.isNotEmpty() }) rows += row; row = mutableListOf() }
                else -> field.append(c)
            }
            i++
        }
        row += field.toString().trim()
        if (row.any { it.isNotEmpty() }) rows += row
        if (rows.isEmpty()) return Table(emptyList(), emptyList())
        val width = rows.maxOf { it.size }
        val norm = rows.map { r -> r + List(width - r.size) { "" } }
        return if (hasHeader) Table(norm.first(), norm.drop(1)) else Table(List(width) { "Colonne ${it + 1}" }, norm)
    }

    fun write(table: Table, delimiter: Char = ';'): String = buildString {
        append('\uFEFF') // BOM : ouverture correcte des accents dans Excel.
        (listOf(table.headers) + table.rows).forEach { r ->
            append(r.joinToString(delimiter.toString()) { escape(it, delimiter) }).append("\r\n")
        }
    }

    private fun escape(v: String, d: Char): String =
        if (v.any { it == d || it == '"' || it == '\n' || it == '\r' }) "\"" + v.replace("\"", "\"\"") + "\"" else v
}

/**
 * Lecture et écriture minimales du format XLSX (Office Open XML) sans bibliothèque lourde :
 * première feuille, chaînes partagées et chaînes en ligne, nombres.
 */
object Xlsx {
    fun read(input: InputStream, maxRows: Int = 20_000): Table {
        val entries = HashMap<String, ByteArray>()
        ZipInputStream(input).use { zip ->
            var e = zip.nextEntry
            while (e != null) {
                val name = e.name
                if (name == "xl/sharedStrings.xml" || name.startsWith("xl/worksheets/sheet") || name == "xl/workbook.xml") {
                    entries[name] = zip.readBytes()
                }
                e = zip.nextEntry
            }
        }
        val shared = entries["xl/sharedStrings.xml"]?.let { parseShared(it) } ?: emptyList()
        val sheetName = entries.keys.filter { it.startsWith("xl/worksheets/sheet") }.minByOrNull {
            it.removePrefix("xl/worksheets/sheet").removeSuffix(".xml").toIntOrNull() ?: Int.MAX_VALUE
        } ?: return Table(emptyList(), emptyList())
        val rows = parseSheet(entries.getValue(sheetName), shared, maxRows)
        if (rows.isEmpty()) return Table(emptyList(), emptyList())
        val width = rows.maxOf { it.size }
        val norm = rows.map { r -> r + List(width - r.size) { "" } }
        return Table(norm.first(), norm.drop(1))
    }

    private fun parser() = SAXParserFactory.newInstance().apply { isNamespaceAware = false }.newSAXParser()

    private fun parseShared(bytes: ByteArray): List<String> {
        val out = mutableListOf<String>()
        parser().parse(bytes.inputStream(), object : DefaultHandler() {
            var inSi = false; var inT = false; val sb = StringBuilder()
            override fun startElement(uri: String?, localName: String?, qName: String, attributes: Attributes?) {
                when (qName.substringAfter(':')) { "si" -> { inSi = true; sb.clear() }; "t" -> inT = inSi }
            }
            override fun endElement(uri: String?, localName: String?, qName: String) {
                when (qName.substringAfter(':')) { "t" -> inT = false; "si" -> { inSi = false; out += sb.toString() } }
            }
            override fun characters(ch: CharArray, start: Int, length: Int) { if (inT) sb.appendRange(ch, start, start + length) }
        })
        return out
    }

    private fun columnIndex(ref: String): Int {
        var n = 0
        for (c in ref) { if (!c.isLetter()) break; n = n * 26 + (c.uppercaseChar() - 'A' + 1) }
        return n - 1
    }

    private fun parseSheet(bytes: ByteArray, shared: List<String>, maxRows: Int): List<List<String>> {
        val rows = mutableListOf<List<String>>()
        parser().parse(bytes.inputStream(), object : DefaultHandler() {
            var row: MutableList<String>? = null
            var col = 0; var type: String? = null; var inV = false; var inIs = false; val sb = StringBuilder()
            override fun startElement(uri: String?, localName: String?, qName: String, a: Attributes) {
                when (qName.substringAfter(':')) {
                    "row" -> row = mutableListOf()
                    "c" -> { col = a.getValue("r")?.let(::columnIndex) ?: (row?.size ?: 0); type = a.getValue("t"); sb.clear() }
                    "v" -> inV = true
                    "is" -> inIs = true
                    "t" -> if (inIs) inV = true
                }
            }
            override fun endElement(uri: String?, localName: String?, qName: String) {
                when (qName.substringAfter(':')) {
                    "v", "t" -> inV = false
                    "is" -> inIs = false
                    "c" -> {
                        val raw = sb.toString()
                        val value = when (type) {
                            "s" -> raw.toIntOrNull()?.let { shared.getOrNull(it) } ?: ""
                            else -> raw.removeSuffix(".0")
                        }
                        row?.let { r -> while (r.size < col) r += ""; if (col >= 0) r += value }
                    }
                    "row" -> { row?.let { if (rows.size < maxRows && it.any { v -> v.isNotBlank() }) rows += it }; row = null }
                }
            }
            override fun characters(ch: CharArray, start: Int, length: Int) { if (inV) sb.appendRange(ch, start, start + length) }
        })
        return rows
    }

    fun write(table: Table, out: OutputStream, sheetName: String = "Livaréo") {
        fun esc(s: String) = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("\"", "&quot;")
        fun col(i: Int): String { var n = i + 1; val sb = StringBuilder(); while (n > 0) { val r = (n - 1) % 26; sb.insert(0, 'A' + r); n = (n - 1) / 26 }; return sb.toString() }
        val sheet = StringBuilder()
        sheet.append("""<?xml version="1.0" encoding="UTF-8" standalone="yes"?><worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData>""")
        (listOf(table.headers) + table.rows).forEachIndexed { r, cells ->
            sheet.append("<row r=\"${r + 1}\">")
            cells.forEachIndexed { c, v ->
                val ref = "${col(c)}${r + 1}"
                val num = v.toDoubleOrNull()
                if (num != null && r > 0 && !v.startsWith("0") && v.length < 12) sheet.append("<c r=\"$ref\"><v>$v</v></c>")
                else sheet.append("<c r=\"$ref\" t=\"inlineStr\"${if (r == 0) " s=\"1\"" else ""}><is><t xml:space=\"preserve\">${esc(v)}</t></is></c>")
            }
            sheet.append("</row>")
        }
        sheet.append("</sheetData></worksheet>")
        val files = linkedMapOf(
            "[Content_Types].xml" to """<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/></Types>""",
            "_rels/.rels" to """<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>""",
            "xl/workbook.xml" to """<?xml version="1.0" encoding="UTF-8" standalone="yes"?><workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets><sheet name="${esc(sheetName.take(31))}" sheetId="1" r:id="rId1"/></sheets></workbook>""",
            "xl/_rels/workbook.xml.rels" to """<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>""",
            "xl/styles.xml" to """<?xml version="1.0" encoding="UTF-8" standalone="yes"?><styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><fonts count="2"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><name val="Calibri"/></font></fonts><fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill></fills><borders count="1"><border/></borders><cellStyleXfs count="1"><xf/></cellStyleXfs><cellXfs count="2"><xf/><xf fontId="1" applyFont="1"/></cellXfs></styleSheet>""",
            "xl/worksheets/sheet1.xml" to sheet.toString(),
        )
        ZipOutputStream(out).use { zip ->
            for ((name, content) in files) {
                zip.putNextEntry(ZipEntry(name)); zip.write(content.toByteArray(Charsets.UTF_8)); zip.closeEntry()
            }
        }
    }

    fun toBytes(table: Table): ByteArray = ByteArrayOutputStream().also { write(table, it) }.toByteArray()
}

/** Champs cibles d'une colonne importée. */
enum class ImportField(val label: String, val hints: List<String>) {
    IGNORE("Ignorer", emptyList()),
    NAME("Nom du client", listOf("nom", "client", "name", "destinataire", "societe", "contact")),
    ADDRESS("Adresse complète", listOf("adresse", "address", "rue", "voie", "street", "adresse 1")),
    HOUSE_NUMBER("Numéro", listOf("numero", "n°", "no", "num")),
    POSTCODE("Code postal", listOf("code postal", "cp", "postcode", "zip", "postal")),
    CITY("Ville", listOf("ville", "city", "commune", "localite")),
    PHONE("Téléphone", listOf("telephone", "tel", "phone", "portable", "mobile")),
    PRIORITY("Priorité", listOf("priorite", "priority", "urgence")),
    WINDOW_START("Début de créneau", listOf("debut", "heure debut", "apres", "from", "start", "creneau debut")),
    WINDOW_END("Fin de créneau", listOf("fin", "heure fin", "avant", "to", "end", "creneau fin", "heure limite")),
    PARCEL_COUNT("Nombre de colis", listOf("colis", "nb colis", "quantite", "qte", "parcels")),
    PARCEL_REF("Référence colis", listOf("reference", "ref", "suivi", "tracking", "code barre", "barcode")),
    INSTRUCTIONS("Instructions", listOf("instructions", "commentaire", "note", "remarque", "consigne")),
    ACCESS_CODE("Code d'accès", listOf("code acces", "digicode", "code")),
    BUILDING("Bâtiment", listOf("batiment", "bat")),
    FLOOR("Étage", listOf("etage", "floor")),
    APARTMENT("Appartement", listOf("appartement", "appt", "apt")),
    WEIGHT("Poids (kg)", listOf("poids", "weight", "kg")),
    SERVICE_MIN("Durée sur place (min)", listOf("duree", "temps sur place", "service")),
    ;

    companion object {
        /** Devine la correspondance des colonnes d'après les en-têtes (modifiable par l'utilisateur). */
        fun guess(headers: List<String>): List<ImportField> {
            val taken = HashSet<ImportField>()
            return headers.map { h ->
                val c = FrenchText.canonical(h)
                val match = entries.filter { it != IGNORE && it !in taken }
                    .map { f -> f to (f.hints.filter { hint -> c == hint || c.contains(hint) }.maxOfOrNull { it.length } ?: 0) }
                    .filter { it.second > 0 }
                    .maxByOrNull { it.second }?.first ?: IGNORE
                if (match != IGNORE) taken += match
                match
            }
        }
    }
}

/** Modèle à remplir proposé à l'utilisateur (CSV et XLSX). */
object ImportTemplate {
    val table = Table(
        listOf("Nom du client", "Adresse", "Code postal", "Ville", "Téléphone", "Priorité", "Début de créneau", "Fin de créneau", "Nombre de colis", "Référence colis", "Instructions"),
        listOf(
            listOf("EXEMPLE FICTIF - Mme Martin", "12 rue de la Paix", "75002", "Paris", "", "normale", "", "10:00", "1", "DEMO-0001", "Sonner deux fois"),
            listOf("EXEMPLE FICTIF - Boulangerie Durand", "8 avenue Jean Jaurès", "93100", "Montreuil", "", "urgente", "11:30", "13:00", "3", "DEMO-0002", "Livraison par l'arrière"),
        ),
    )
}
