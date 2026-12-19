package com.smktech.livareo.data.files

import android.content.Context
import android.content.Intent
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.ImageDecoder
import android.graphics.Matrix
import android.graphics.Paint
import android.graphics.Typeface
import android.graphics.pdf.PdfDocument
import android.graphics.pdf.PdfRenderer
import android.net.Uri
import android.os.Build
import android.provider.OpenableColumns
import androidx.core.content.FileProvider
import androidx.exifinterface.media.ExifInterface
import com.google.mlkit.vision.common.InputImage
import com.google.mlkit.vision.text.TextRecognition
import com.google.mlkit.vision.text.latin.TextRecognizerOptions
import com.smktech.livareo.data.db.StopEntity
import com.smktech.livareo.data.db.TourWithStops
import com.smktech.livareo.domain.model.TimeWindow
import com.smktech.livareo.domain.parsing.CsvParser
import com.smktech.livareo.domain.parsing.Table
import com.smktech.livareo.domain.parsing.Xlsx
import dagger.hilt.android.qualifiers.ApplicationContext
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.suspendCancellableCoroutine
import kotlinx.coroutines.withContext
import java.io.File
import java.io.FileOutputStream
import java.time.LocalDate
import java.time.format.DateTimeFormatter
import java.util.Locale
import javax.inject.Inject
import javax.inject.Singleton
import kotlin.coroutines.resume
import kotlin.coroutines.resumeWithException

/** Contenu lu depuis un fichier choisi par l'utilisateur (Storage Access Framework). */
sealed interface ImportedContent {
    data class Tabular(val table: Table, val fileName: String) : ImportedContent
    data class Text(val text: String, val fileName: String, val fromOcr: Boolean) : ImportedContent
}

/** OCR local ML Kit (modèle latin intégré à l'APK) : aucune image n'est envoyée sur Internet. */
@Singleton
class OcrEngine @Inject constructor() {
    private val recognizer by lazy { TextRecognition.getClient(TextRecognizerOptions.DEFAULT_OPTIONS) }

    suspend fun recognize(bitmap: Bitmap, rotation: Int = 0): String = suspendCancellableCoroutine { cont ->
        recognizer.process(InputImage.fromBitmap(bitmap, rotation))
            .addOnSuccessListener { result ->
                // Reconstitue les lignes dans l'ordre de lecture (haut → bas, gauche → droite).
                val lines = result.textBlocks.flatMap { it.lines }
                    .sortedWith(compareBy({ (it.boundingBox?.top ?: 0) / 12 }, { it.boundingBox?.left ?: 0 }))
                cont.resume(lines.joinToString("\n") { it.text })
            }
            .addOnFailureListener { cont.resumeWithException(it) }
    }
}

@Singleton
class FileImporter @Inject constructor(
    @ApplicationContext private val context: Context,
    private val ocr: OcrEngine,
) {
    fun displayName(uri: Uri): String = runCatching {
        context.contentResolver.query(uri, arrayOf(OpenableColumns.DISPLAY_NAME), null, null, null)?.use { c ->
            if (c.moveToFirst()) c.getString(0) else null
        }
    }.getOrNull() ?: uri.lastPathSegment ?: "fichier"

    /** Lit un fichier en arrière-plan (jamais sur le fil d'interface). */
    suspend fun read(uri: Uri): ImportedContent = withContext(Dispatchers.IO) {
        val name = displayName(uri)
        val mime = context.contentResolver.getType(uri).orEmpty()
        val lower = name.lowercase(Locale.ROOT)
        when {
            lower.endsWith(".xlsx") || mime.contains("spreadsheetml") ->
                ImportedContent.Tabular(context.contentResolver.openInputStream(uri)!!.use { Xlsx.read(it) }, name)
            lower.endsWith(".csv") || mime.contains("csv") || mime.contains("comma-separated") ->
                ImportedContent.Tabular(CsvParser.parse(readText(uri)), name)
            lower.endsWith(".pdf") || mime == "application/pdf" -> ImportedContent.Text(ocrPdf(uri), name, fromOcr = true)
            mime.startsWith("image/") || lower.endsWith(".jpg") || lower.endsWith(".jpeg") || lower.endsWith(".png") ->
                ImportedContent.Text(ocr.recognize(loadBitmap(uri)), name, fromOcr = true)
            else -> {
                val text = readText(uri)
                // Un TXT tabulé ou séparé par points-virgules est traité comme un tableau.
                val first = text.lineSequence().firstOrNull().orEmpty()
                if (first.count { it == ';' || it == '\t' } >= 2) ImportedContent.Tabular(CsvParser.parse(text), name)
                else ImportedContent.Text(text, name, fromOcr = false)
            }
        }
    }

    private fun readText(uri: Uri): String {
        val bytes = context.contentResolver.openInputStream(uri)!!.use { it.readBytes() }
        val utf8 = bytes.toString(Charsets.UTF_8)
        // Fichiers Excel « CSV (séparateur point-virgule) » souvent encodés en Windows-1252.
        return if (utf8.contains('\uFFFD')) bytes.toString(charset("windows-1252")) else utf8
    }

    /** Charge une image en corrigeant l'orientation EXIF et en limitant la taille (mémoire). */
    fun loadBitmap(uri: Uri, maxSide: Int = 2400): Bitmap {
        val bmp = if (Build.VERSION.SDK_INT >= 28) {
            ImageDecoder.decodeBitmap(ImageDecoder.createSource(context.contentResolver, uri)) { decoder, info, _ ->
                val scale = maxOf(info.size.width, info.size.height).toFloat() / maxSide
                if (scale > 1f) decoder.setTargetSize((info.size.width / scale).toInt(), (info.size.height / scale).toInt())
                decoder.allocator = ImageDecoder.ALLOCATOR_SOFTWARE
            }
        } else {
            val opts = BitmapFactory.Options().apply { inJustDecodeBounds = true }
            context.contentResolver.openInputStream(uri)!!.use { BitmapFactory.decodeStream(it, null, opts) }
            var sample = 1
            while (maxOf(opts.outWidth, opts.outHeight) / sample > maxSide) sample *= 2
            val decoded = context.contentResolver.openInputStream(uri)!!.use {
                BitmapFactory.decodeStream(it, null, BitmapFactory.Options().apply { inSampleSize = sample })
            }!!
            val rotation = context.contentResolver.openInputStream(uri)?.use {
                when (ExifInterface(it).getAttributeInt(ExifInterface.TAG_ORIENTATION, ExifInterface.ORIENTATION_NORMAL)) {
                    ExifInterface.ORIENTATION_ROTATE_90 -> 90f; ExifInterface.ORIENTATION_ROTATE_180 -> 180f
                    ExifInterface.ORIENTATION_ROTATE_270 -> 270f; else -> 0f
                }
            } ?: 0f
            if (rotation == 0f) decoded else Bitmap.createBitmap(decoded, 0, 0, decoded.width, decoded.height, Matrix().apply { postRotate(rotation) }, true)
        }
        return bmp
    }

    /** PDF numérisé : chaque page est rendue en image puis lue par l'OCR local (20 pages max). */
    private suspend fun ocrPdf(uri: Uri): String {
        val sb = StringBuilder()
        context.contentResolver.openFileDescriptor(uri, "r")!!.use { pfd ->
            PdfRenderer(pfd).use { renderer ->
                for (i in 0 until minOf(renderer.pageCount, 20)) {
                    renderer.openPage(i).use { page ->
                        val scale = 2
                        val bmp = Bitmap.createBitmap(page.width * scale, page.height * scale, Bitmap.Config.ARGB_8888)
                        bmp.eraseColor(Color.WHITE)
                        page.render(bmp, null, null, PdfRenderer.Page.RENDER_MODE_FOR_DISPLAY)
                        sb.append(ocr.recognize(bmp)).append("\n\n")
                        bmp.recycle()
                    }
                }
            }
        }
        return sb.toString()
    }
}

@Singleton
class FileExporter @Inject constructor(@ApplicationContext private val context: Context) {
    private val dir get() = File(context.cacheDir, "exports").apply { mkdirs() }

    fun tourTable(t: TourWithStops): Table = Table(
        listOf("Ordre", "Client", "Adresse", "Code postal", "Ville", "Latitude", "Longitude", "Téléphone", "Priorité", "Créneau",
            "Colis", "Référence", "Zone véhicule", "Statut", "Motif", "Heure prévue", "Heure de traitement", "Instructions"),
        t.ordered.mapIndexed { i, s ->
            listOf(
                (i + 1).toString(), s.customerName.orEmpty(), s.addressLine, s.postcode.orEmpty(), s.city.orEmpty(),
                s.lat?.let { "%.6f".format(Locale.US, it) }.orEmpty(), s.lng?.let { "%.6f".format(Locale.US, it) }.orEmpty(),
                s.phone.orEmpty(), s.priority.label, s.window.describe(), s.parcelCount.toString(), s.parcelRef.orEmpty(),
                s.vehicleZone.label, s.status.label, s.statusReason.orEmpty(), s.etaEpoch?.let(::hm).orEmpty(),
                s.completedAt?.let(::hm).orEmpty(), s.instructions.orEmpty(),
            )
        },
    )

    private fun hm(epoch: Long) = DateTimeFormatter.ofPattern("HH:mm").withZone(java.time.ZoneId.systemDefault()).format(java.time.Instant.ofEpochMilli(epoch))

    private fun safeName(t: TourWithStops) = "livareo_" + t.tour.name.replace(Regex("[^A-Za-z0-9_-]+"), "_").take(40) + "_" + t.tour.date

    fun csv(t: TourWithStops): File = File(dir, safeName(t) + ".csv").apply { writeText(CsvParser.write(tourTable(t))) }

    fun xlsx(t: TourWithStops): File = File(dir, safeName(t) + ".xlsx").apply { outputStream().use { Xlsx.write(tourTable(t), it) } }

    fun template(xlsx: Boolean): File = if (xlsx) {
        File(dir, "modele_import_livareo.xlsx").apply { outputStream().use { Xlsx.write(com.smktech.livareo.domain.parsing.ImportTemplate.table, it) } }
    } else File(dir, "modele_import_livareo.csv").apply { writeText(CsvParser.write(com.smktech.livareo.domain.parsing.ImportTemplate.table)) }

    fun json(name: String, content: String): File = File(dir, name).apply { writeText(content) }

    fun text(t: TourWithStops): String = buildString {
        appendLine("Tournée « ${t.tour.name} » — ${t.tour.date.format(DateTimeFormatter.ofPattern("dd/MM/yyyy"))}")
        appendLine("${t.done}/${t.total} livrées · ${t.failed} échec(s)")
        t.tour.plannedDistanceM?.let { appendLine("Distance prévue : %.1f km%s".format(it / 1000.0, if (t.tour.approximate) " (approximative)" else "")) }
        appendLine()
        t.ordered.forEachIndexed { i, s ->
            appendLine("${i + 1}. ${s.title} — ${s.fullAddress}")
            val extra = listOfNotNull(s.window.describe().ifBlank { null }, "${s.parcelCount} colis", s.status.label).joinToString(" · ")
            appendLine("   $extra")
        }
        appendLine()
        append("Généré par Livaréo by SMKTECH")
    }

    /** Bilan PDF (A4) : en-tête, résumé et tableau des arrêts. */
    fun pdf(t: TourWithStops): File {
        val doc = PdfDocument()
        val w = 595; val h = 842
        val title = Paint().apply { textSize = 18f; typeface = Typeface.DEFAULT_BOLD; color = Color.rgb(8, 30, 51) }
        val normal = Paint().apply { textSize = 9.5f; color = Color.rgb(17, 24, 39) }
        val small = Paint().apply { textSize = 8f; color = Color.DKGRAY }
        val bold = Paint(normal).apply { typeface = Typeface.DEFAULT_BOLD }
        val accent = Paint().apply { color = Color.rgb(8, 126, 190) }
        var pageNo = 0
        var page = doc.startPage(PdfDocument.PageInfo.Builder(w, h, ++pageNo).create())
        var c: Canvas = page.canvas
        var y = 40f
        fun header() {
            c.drawRect(0f, 0f, w.toFloat(), 6f, accent)
            c.drawText("Livaréo — bilan de tournée", 40f, y, title); y += 20f
            c.drawText("${t.tour.name} · ${t.tour.date.format(DateTimeFormatter.ofPattern("dd/MM/yyyy"))}", 40f, y, normal); y += 24f
        }
        fun newPageIfNeeded(need: Float) {
            if (y + need > h - 40) {
                c.drawText("© SMKTECH — Tous droits réservés · page $pageNo", 40f, h - 20f, small)
                doc.finishPage(page)
                page = doc.startPage(PdfDocument.PageInfo.Builder(w, h, ++pageNo).create()); c = page.canvas; y = 40f
            }
        }
        header()
        val summary = buildList {
            add("Livraisons : ${t.done} livrées / ${t.total} · ${t.failed} échec(s) · ${t.remaining} restante(s)")
            t.tour.plannedDistanceM?.let { add("Distance prévue : %.1f km%s".format(it / 1000.0, if (t.tour.approximate) " (estimation à vol d'oiseau)" else "")) }
            if (t.tour.measuredDistanceM > 0) add("Distance mesurée (GPS) : %.1f km".format(t.tour.measuredDistanceM / 1000.0))
            t.tour.optimizationProvider?.let { add("Calcul : $it") }
        }
        summary.forEach { c.drawText(it, 40f, y, normal); y += 14f }
        y += 10f
        val cols = floatArrayOf(40f, 62f, 230f, 420f, 470f, 520f)
        listOf("#", "Client / adresse", "Créneau", "Colis", "Statut", "Heure").forEachIndexed { i, s -> c.drawText(s, cols[i], y, bold) }
        y += 6f; c.drawLine(40f, y, w - 40f, y, small); y += 12f
        t.ordered.forEachIndexed { i, s ->
            newPageIfNeeded(30f)
            c.drawText((i + 1).toString(), cols[0], y, normal)
            c.drawText(s.title.take(34), cols[1], y, bold)
            c.drawText(s.window.describe().take(32), cols[2], y, normal)
            c.drawText(s.parcelCount.toString(), cols[3], y, normal)
            c.drawText(s.status.label.take(10), cols[4], y, normal)
            c.drawText((s.completedAt ?: s.etaEpoch)?.let(::hm).orEmpty(), cols[5], y, normal)
            y += 11f
            c.drawText(s.fullAddress.take(70), cols[1], y, small)
            y += 14f
        }
        c.drawText("© SMKTECH — Tous droits réservés · page $pageNo", 40f, h - 20f, small)
        doc.finishPage(page)
        val f = File(dir, safeName(t) + ".pdf")
        FileOutputStream(f).use { doc.writeTo(it) }
        doc.close()
        return f
    }

    fun shareIntent(file: File, mime: String): Intent {
        val uri = FileProvider.getUriForFile(context, context.packageName + ".files", file)
        return Intent(Intent.ACTION_SEND).apply {
            type = mime
            putExtra(Intent.EXTRA_STREAM, uri)
            addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION)
        }.let { Intent.createChooser(it, "Partager") }
    }

    fun shareText(text: String): Intent = Intent.createChooser(
        Intent(Intent.ACTION_SEND).apply { type = "text/plain"; putExtra(Intent.EXTRA_TEXT, text) }, "Partager la tournée",
    )
}

/** Stockage privé des preuves de livraison (dossier interne, non sauvegardé, non partagé). */
@Singleton
class ProofStorage @Inject constructor(@ApplicationContext private val context: Context) {
    private val dir get() = File(context.filesDir, "proofs").apply { mkdirs() }

    fun newPhotoFile(stopId: String): File = File(dir, "photo_${stopId}_${System.currentTimeMillis()}.jpg")
    fun uriFor(file: File): Uri = FileProvider.getUriForFile(context, context.packageName + ".files", file)

    /** Compresse la photo de preuve (1600 px, JPEG 80 %) pour limiter le stockage. */
    fun compressPhoto(file: File) {
        val opts = BitmapFactory.Options().apply { inJustDecodeBounds = true }
        BitmapFactory.decodeFile(file.path, opts)
        if (opts.outWidth <= 0) return
        var sample = 1
        while (maxOf(opts.outWidth, opts.outHeight) / sample > 1600) sample *= 2
        val bmp = BitmapFactory.decodeFile(file.path, BitmapFactory.Options().apply { inSampleSize = sample }) ?: return
        val rotation = when (ExifInterface(file.path).getAttributeInt(ExifInterface.TAG_ORIENTATION, ExifInterface.ORIENTATION_NORMAL)) {
            ExifInterface.ORIENTATION_ROTATE_90 -> 90f; ExifInterface.ORIENTATION_ROTATE_180 -> 180f
            ExifInterface.ORIENTATION_ROTATE_270 -> 270f; else -> 0f
        }
        val rotated = if (rotation == 0f) bmp else Bitmap.createBitmap(bmp, 0, 0, bmp.width, bmp.height, Matrix().apply { postRotate(rotation) }, true)
        FileOutputStream(file).use { rotated.compress(Bitmap.CompressFormat.JPEG, 80, it) }
    }

    fun saveSignature(stopId: String, bitmap: Bitmap): File =
        File(dir, "signature_${stopId}_${System.currentTimeMillis()}.png").apply { FileOutputStream(this).use { bitmap.compress(Bitmap.CompressFormat.PNG, 100, it) } }

    /** Fichier temporaire de capture pour l'OCR (supprimé après extraction sauf choix contraire). */
    fun newCaptureFile(): File = File(File(context.cacheDir, "captures").apply { mkdirs() }, "scan_${System.currentTimeMillis()}.jpg")
    fun clearCaptures() { File(context.cacheDir, "captures").listFiles()?.forEach { it.delete() } }
}

fun StopEntity.windowText(): String = window.describe()
fun formatDate(d: LocalDate): String = d.format(DateTimeFormatter.ofPattern("EEEE d MMMM", Locale.FRENCH)).replaceFirstChar { it.uppercase() }
fun minutesText(min: Int?): String = TimeWindow.fmt(min)
