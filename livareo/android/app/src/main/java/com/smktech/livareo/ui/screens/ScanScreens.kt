package com.smktech.livareo.ui.screens

import android.content.Context
import android.graphics.Bitmap
import android.graphics.ColorMatrix
import android.graphics.ColorMatrixColorFilter
import android.graphics.Paint
import android.net.Uri
import android.widget.Toast
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.PickVisualMediaRequest
import androidx.activity.result.contract.ActivityResultContracts
import androidx.camera.core.CameraSelector
import androidx.camera.core.ImageAnalysis
import androidx.camera.core.ImageCapture
import androidx.camera.core.ImageCaptureException
import androidx.camera.core.Preview
import androidx.camera.lifecycle.ProcessCameraProvider
import androidx.camera.view.PreviewView
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.CameraAlt
import androidx.compose.material.icons.filled.DocumentScanner
import androidx.compose.material.icons.filled.Edit
import androidx.compose.material.icons.filled.Image
import androidx.compose.material.icons.filled.PictureAsPdf
import androidx.compose.material.icons.filled.QrCodeScanner
import androidx.compose.material.icons.filled.UploadFile
import androidx.compose.material.icons.filled.Inventory2
import androidx.compose.material3.AlertDialog
import com.smktech.livareo.ui.components.Button
import androidx.compose.material3.Checkbox
import com.smktech.livareo.ui.components.FilterChip
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import com.smktech.livareo.ui.components.OutlinedButton
import androidx.compose.material3.Scaffold
import com.smktech.livareo.ui.components.Switch
import androidx.compose.material3.Text
import com.smktech.livareo.ui.components.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalLifecycleOwner
import androidx.compose.ui.unit.dp
import androidx.compose.ui.viewinterop.AndroidView
import androidx.core.content.ContextCompat
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.lifecycle.ViewModel
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewModelScope
import androidx.navigation.NavHostController
import com.google.mlkit.vision.barcode.BarcodeScannerOptions
import com.google.mlkit.vision.barcode.BarcodeScanning
import com.google.mlkit.vision.barcode.common.Barcode
import com.google.mlkit.vision.common.InputImage
import com.smktech.livareo.data.db.StopEntity
import com.smktech.livareo.data.db.TourEntity
import com.smktech.livareo.data.db.TourWithStops
import com.smktech.livareo.data.files.FileImporter
import com.smktech.livareo.data.files.ImportedContent
import com.smktech.livareo.data.files.OcrEngine
import com.smktech.livareo.data.files.ProofStorage
import com.smktech.livareo.data.remote.GeocodeVerdict
import com.smktech.livareo.data.remote.GeocodingService
import com.smktech.livareo.data.repo.SettingsRepository
import com.smktech.livareo.data.repo.TourRepository
import com.smktech.livareo.domain.model.GeocodeQuality
import com.smktech.livareo.domain.parsing.AddressExtractor
import com.smktech.livareo.domain.parsing.DuplicateCandidate
import com.smktech.livareo.domain.parsing.DuplicateDetector
import com.smktech.livareo.domain.parsing.DuplicateKind
import com.smktech.livareo.domain.parsing.ExtractedAddress
import com.smktech.livareo.domain.parsing.StopDraft
import com.smktech.livareo.platform.Haptics
import com.smktech.livareo.ui.components.BannerKind
import com.smktech.livareo.ui.components.InfoBanner
import com.smktech.livareo.ui.components.LabeledField
import com.smktech.livareo.ui.components.LivareoTopBar
import com.smktech.livareo.ui.components.SectionCard
import com.smktech.livareo.ui.components.SettingRow
import com.smktech.livareo.ui.components.tr
import com.smktech.livareo.ui.navigation.Routes
import com.smktech.livareo.ui.theme.LocalStatusColors
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch
import java.io.File
import java.time.LocalDate
import java.util.concurrent.Executors
import javax.inject.Inject

// ============================================================ Choix de la tournée cible

@HiltViewModel
class TourPickerViewModel @Inject constructor(private val repo: TourRepository) : ViewModel() {
    val tours = repo.observeActiveTours().stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())
    fun quickTour(onDone: (String) -> Unit) = viewModelScope.launch {
        onDone(repo.saveTour(TourEntity(name = "Tournée du " + com.smktech.livareo.data.files.formatDate(LocalDate.now()).lowercase())))
    }
}

@Composable
fun TourPicker(selected: String?, onSelect: (String) -> Unit, vm: TourPickerViewModel = hiltViewModel()) {
    val tours by vm.tours.collectAsStateWithLifecycle()
    SectionCard(title = tr("Tournée de destination", "Target route")) {
        FlowRow(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            tours.take(8).forEach { t -> FilterChip(selected == t.tour.id, { onSelect(t.tour.id) }, label = { Text(t.tour.name) }) }
            FilterChip(false, { vm.quickTour(onSelect) }, label = { Text(tr("+ Nouvelle tournée", "+ New route")) })
        }
    }
}

// ============================================================ Écran Scanner (onglet)

@Composable
fun ScannerHubScreen(nav: NavHostController) {
    Scaffold(topBar = { com.smktech.livareo.ui.components.BrandTopBar(tr("Scanner", "Scan")) }) { pad ->
        Column(Modifier.padding(pad).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            SectionCard(onClick = { nav.navigate(Routes.Ocr()) }) {
                SettingRow(tr("Scanner des adresses (OCR)", "Scan addresses (OCR)"), tr("Étiquettes, bons de livraison, listes, captures d'écran, PDF numérisés. Reconnaissance sur l'appareil.", "Labels, delivery notes, lists, screenshots, scanned PDFs. On-device recognition."), Icons.Filled.DocumentScanner)
            }
            SectionCard(onClick = { nav.navigate(Routes.Barcode(null, "FIND")) }) {
                SettingRow(tr("Lire un code-barres", "Read a barcode"), tr("Retrouver un colis dans vos tournées (Code 128, Code 39, EAN-13, QR, Data Matrix, PDF417).", "Find a parcel in your routes."), Icons.Filled.QrCodeScanner)
            }
            SectionCard(onClick = { nav.navigate(Routes.Import()) }) {
                SettingRow(tr("Importer un fichier", "Import a file"), tr("CSV, Excel, PDF, texte, images ou presse-papiers.", "CSV, Excel, PDF, text, images or clipboard."), Icons.Filled.UploadFile)
            }
            InfoBanner(tr("Les photos d'étiquettes sont analysées sur le téléphone et supprimées après extraction (réglable dans Confidentialité). Rien n'est envoyé à une intelligence artificielle externe.", "Label photos are processed on the phone and deleted after extraction."))
        }
    }
}

// ============================================================ Écran 8 : scanner OCR

data class OcrItem(
    val extracted: ExtractedAddress,
    val draft: StopDraft,
    val selected: Boolean,
    val verdict: GeocodeVerdict? = null,
    val checking: Boolean = false,
    val duplicate: DuplicateKind? = null,
)

@HiltViewModel
class OcrViewModel @Inject constructor(
    private val ocr: OcrEngine,
    private val importer: FileImporter,
    private val storage: ProofStorage,
    private val geocoding: GeocodingService,
    private val repo: TourRepository,
    private val settings: SettingsRepository,
    private val ai: com.smktech.livareo.data.files.AiAddressFinder,
) : ViewModel() {
    val items = MutableStateFlow<List<OcrItem>>(emptyList())
    val busy = MutableStateFlow(false)
    val message = MutableStateFlow<String?>(null)
    val rawText = MutableStateFlow("")
    val captures = mutableListOf<File>()

    fun newCaptureFile(): File = storage.newCaptureFile().also { captures += it }

    fun processFile(file: File, crop: Boolean) = viewModelScope.launch {
        busy.value = true
        runCatching {
            var bmp = importer.loadBitmap(Uri.fromFile(file))
            if (crop) bmp = Bitmap.createBitmap(bmp, (bmp.width * 0.06).toInt(), (bmp.height * 0.12).toInt(), (bmp.width * 0.88).toInt(), (bmp.height * 0.76).toInt())
            recognize(bmp)
        }.onFailure { message.value = "Lecture impossible : ${it.message}" }
        if (!settings.current().keepScanPhotos) { file.delete(); captures.remove(file) }
        busy.value = false
    }

    fun processUris(uris: List<Uri>) = viewModelScope.launch {
        busy.value = true
        for (u in uris) {
            runCatching {
                when (val c = importer.read(u)) {
                    is ImportedContent.Text -> addText(c.text)
                    is ImportedContent.Tabular -> message.value = "Fichier tableur : utilisez « Importer un fichier » pour choisir les colonnes."
                }
            }.onFailure { message.value = "Lecture impossible : ${it.message}" }
        }
        busy.value = false
    }

    private suspend fun recognize(bmp: Bitmap) {
        var text = ocr.recognize(bmp)
        if (AddressExtractor.extract(text).isEmpty() && ai.find(text).isEmpty()) {
            // Amélioration de lisibilité : niveaux de gris et contraste renforcé, puis nouvel essai.
            text = ocr.recognize(enhance(bmp))
        }
        addText(text)
    }

    private fun enhance(src: Bitmap): Bitmap {
        val out = Bitmap.createBitmap(src.width, src.height, Bitmap.Config.ARGB_8888)
        val cm = ColorMatrix().apply { setSaturation(0f) }
        val contrast = 1.6f; val t = (-0.5f * contrast + 0.5f) * 255f
        cm.postConcat(ColorMatrix(floatArrayOf(contrast, 0f, 0f, 0f, t, 0f, contrast, 0f, 0f, t, 0f, 0f, contrast, 0f, t, 0f, 0f, 0f, 1f, 0f)))
        android.graphics.Canvas(out).drawBitmap(src, 0f, 0f, Paint().apply { colorFilter = ColorMatrixColorFilter(cm) })
        return out
    }

    private suspend fun addText(text: String) {
        rawText.value = (rawText.value + "\n" + text).trim()
        // Règles (étiquettes structurées) + IA sur l'appareil (feuilles et listes libres).
        val found = com.smktech.livareo.data.files.AiAddressFinder.merge(AddressExtractor.extract(text), ai.find(text))
        if (found.isEmpty()) message.value = "Aucune adresse reconnue. Rapprochez-vous, évitez les reflets ou saisissez l'adresse."
        items.value = items.value + found.map { OcrItem(it, it.draft, selected = !it.isSender) }
    }

    fun refreshDuplicates(tourId: String?) = viewModelScope.launch {
        val existing = tourId?.let { repo.getTour(it) }?.stops.orEmpty()
        val list = items.value
        val candidates = existing.map { DuplicateCandidate("e:" + it.id, it.customerName, it.fullAddress, it.parcelRef) } +
            list.mapIndexed { i, it -> DuplicateCandidate("n:$i", it.draft.customerName, it.draft.addressQuery, it.draft.parcelRef) }
        val groups = DuplicateDetector.detect(candidates)
        items.value = list.mapIndexed { i, it -> it.copy(duplicate = groups.firstOrNull { g -> "n:$i" in g.ids }?.kind) }
    }

    fun verifyAll() = viewModelScope.launch {
        items.value.forEachIndexed { i, item ->
            if (item.verdict != null) return@forEachIndexed
            update(i) { it.copy(checking = true) }
            val v = runCatching { geocoding.verify(item.draft.addressQuery) }.getOrNull()
            update(i) { it.copy(checking = false, verdict = v) }
        }
    }

    fun update(i: Int, f: (OcrItem) -> OcrItem) { items.value = items.value.toMutableList().also { if (i in it.indices) it[i] = f(it[i]) } }
    fun edit(i: Int, draft: StopDraft) = update(i) { it.copy(draft = draft, verdict = null) }.also { verifyAll() }

    fun addSelected(tourId: String, onDone: (Int) -> Unit) = viewModelScope.launch {
        val service = settings.current().defaultServiceMin
        val stops = items.value.filter { it.selected }.map { item ->
            val c = item.verdict?.confident
            item.draft.toStop(tourId, c, service, quality = when {
                c != null -> GeocodeQuality.VALIDATED
                item.verdict == null -> GeocodeQuality.PENDING
                else -> GeocodeQuality.APPROXIMATE
            })
        }
        repo.saveStops(stops, "Ajout par scan OCR")
        if (!settings.current().keepScanPhotos) storage.clearCaptures()
        items.value = emptyList(); rawText.value = ""
        onDone(stops.size)
    }

    override fun onCleared() {
        if (captures.isNotEmpty()) viewModelScope.launch { if (!settings.current().keepScanPhotos) storage.clearCaptures() }
        super.onCleared()
    }
}

@Composable
fun OcrScreen(tourId: String?, nav: NavHostController, vm: OcrViewModel = hiltViewModel()) {
    val context = LocalContext.current
    var target by remember { mutableStateOf(tourId) }
    val items by vm.items.collectAsStateWithLifecycle()
    val busy by vm.busy.collectAsStateWithLifecycle()
    val message by vm.message.collectAsStateWithLifecycle()
    var cameraOn by remember { mutableStateOf(false) }
    var serial by remember { mutableStateOf(false) }
    var crop by remember { mutableStateOf(true) }
    var editing by remember { mutableStateOf<Int?>(null) }
    var showRaw by remember { mutableStateOf(false) }
    val capture = remember { ImageCapture.Builder().setCaptureMode(ImageCapture.CAPTURE_MODE_MAXIMIZE_QUALITY).build() }
    val camPerm = rememberPermissionLauncher(android.Manifest.permission.CAMERA) { if (it) cameraOn = true }
    val pickImages = rememberLauncherForActivityResult(ActivityResultContracts.PickMultipleVisualMedia(10)) { if (it.isNotEmpty()) vm.processUris(it) }
    val pickPdf = rememberLauncherForActivityResult(ActivityResultContracts.OpenDocument()) { it?.let { u -> vm.processUris(listOf(u)) } }
    LaunchedEffect(items.size, target) { if (items.isNotEmpty()) { vm.refreshDuplicates(target); vm.verifyAll() } }
    LaunchedEffect(message) { message?.let { Toast.makeText(context, it, Toast.LENGTH_LONG).show(); vm.message.value = null } }
    Scaffold(topBar = { LivareoTopBar(tr("Scanner OCR", "OCR scanner"), onBack = { nav.popBackStack() }) }) { pad ->
        LazyColumn(Modifier.padding(pad), contentPadding = PaddingValues(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            if (tourId == null) item { TourPicker(target, { target = it }) }
            item {
                if (cameraOn) {
                    Box(Modifier.fillMaxWidth().height(380.dp)) {
                        CameraPreview(Modifier.fillMaxSize(), capture = capture)
                        if (crop) Box(Modifier.fillMaxSize().padding(horizontal = 20.dp, vertical = 45.dp).border(3.dp, Color.White, MaterialTheme.shapes.medium))
                    }
                    Spacer(Modifier.height(8.dp))
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        Button(onClick = {
                            val f = vm.newCaptureFile()
                            capture.takePicture(ImageCapture.OutputFileOptions.Builder(f).build(), ContextCompat.getMainExecutor(context), object : ImageCapture.OnImageSavedCallback {
                                override fun onImageSaved(output: ImageCapture.OutputFileResults) { vm.processFile(f, crop); if (!serial) cameraOn = false }
                                override fun onError(exception: ImageCaptureException) { Toast.makeText(context, exception.message, Toast.LENGTH_LONG).show() }
                            })
                        }, Modifier.weight(1f).height(56.dp), enabled = !busy) { Icon(Icons.Filled.CameraAlt, null); Text(tr(" Photographier", " Capture")) }
                        OutlinedButton(onClick = { cameraOn = false }, Modifier.height(56.dp)) { Text(tr("Fermer", "Close")) }
                    }
                } else {
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        Button(onClick = { camPerm() }, Modifier.weight(1f)) { Icon(Icons.Filled.CameraAlt, null); Text(tr(" Caméra", " Camera")) }
                        OutlinedButton(onClick = { pickImages.launch(PickVisualMediaRequest(ActivityResultContracts.PickVisualMedia.ImageOnly)) }, Modifier.weight(1f)) { Icon(Icons.Filled.Image, null); Text(tr(" Galerie", " Gallery")) }
                        OutlinedButton(onClick = { pickPdf.launch(arrayOf("application/pdf")) }, Modifier.weight(1f)) { Icon(Icons.Filled.PictureAsPdf, null); Text(" PDF") }
                    }
                }
            }
            item {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Text(tr("Scan en série", "Serial scan"), Modifier.weight(1f)); Switch(serial, { serial = it })
                    Spacer(Modifier.width(12.dp))
                    Text(tr("Cadrage", "Framing"), Modifier.weight(1f)); Switch(crop, { crop = it })
                }
            }
            if (busy) item { LinearProgressIndicator(Modifier.fillMaxWidth()) }
            if (items.isNotEmpty()) item {
                Text(tr("${items.size} adresse(s) détectée(s) — vérifiez avant d'ajouter", "${items.size} address(es) found — check before adding"), style = MaterialTheme.typography.titleMedium)
            }
            itemsIndexed(items) { i, it -> OcrItemCard(it, onToggle = { v -> vm.update(i) { x -> x.copy(selected = v) } }, onEdit = { editing = i }) }
            if (items.isNotEmpty()) item {
                TextButton(onClick = { showRaw = !showRaw }) { Text(if (showRaw) tr("Masquer le texte lu", "Hide raw text") else tr("Voir le texte lu", "Show raw text")) }
            }
            if (showRaw) item { val raw by vm.rawText.collectAsStateWithLifecycle(); Text(raw, style = MaterialTheme.typography.bodySmall) }
            if (items.any { it.selected }) item {
                Button(onClick = {
                    val t = target ?: return@Button Toast.makeText(context, "Choisissez une tournée.", Toast.LENGTH_SHORT).show()
                    vm.addSelected(t) { n -> Toast.makeText(context, "$n livraison(s) ajoutée(s).", Toast.LENGTH_SHORT).show(); nav.popBackStack(); nav.navigate(Routes.TourDetail(t)) }
                }, Modifier.fillMaxWidth().height(56.dp), enabled = target != null) { Text(tr("Ajouter ${items.count { it.selected }} livraison(s)", "Add ${items.count { it.selected }} deliveries")) }
            }
        }
    }
    editing?.let { i -> items.getOrNull(i)?.let { item -> DraftEditDialog(item.draft, { editing = null }) { vm.edit(i, it); editing = null } } }
}

@Composable
private fun OcrItemCard(item: OcrItem, onToggle: (Boolean) -> Unit, onEdit: () -> Unit) {
    val status = LocalStatusColors.current
    SectionCard {
        Row(verticalAlignment = Alignment.Top) {
            Checkbox(item.selected, onToggle)
            Column(Modifier.weight(1f)) {
                if (item.extracted.isSender) Text(tr("Expéditeur (non coché par défaut)", "Sender (unchecked by default)"), color = status.warning, style = MaterialTheme.typography.labelMedium)
                item.draft.customerName?.let { Text(it, style = MaterialTheme.typography.titleSmall) }
                Text(item.draft.addressQuery.ifBlank { tr("Adresse incomplète", "Incomplete address") })
                item.draft.parcelRef?.let { Text(tr("Réf. ", "Ref. ") + it, style = MaterialTheme.typography.labelSmall) }
                item.draft.uncertainties.forEach { Text("⚠ $it", color = status.warning, style = MaterialTheme.typography.labelMedium) }
                when {
                    item.checking -> Text(tr("Vérification de l'adresse…", "Checking address…"), style = MaterialTheme.typography.labelMedium)
                    item.verdict?.confident != null -> Text("✓ " + item.verdict.confident.label, color = status.success, style = MaterialTheme.typography.labelMedium)
                    item.verdict != null -> Text("⚠ " + (item.verdict.message ?: ""), color = status.warning, style = MaterialTheme.typography.labelMedium)
                }
                item.duplicate?.let { Text("⧉ " + it.label, color = if (it == DuplicateKind.SAME_ADDRESS) MaterialTheme.colorScheme.primary else status.danger, style = MaterialTheme.typography.labelMedium) }
            }
            IconButton(onClick = onEdit) { Icon(Icons.Filled.Edit, tr("Corriger", "Edit")) }
        }
    }
}

@Composable
fun DraftEditDialog(draft: StopDraft, onDismiss: () -> Unit, onSave: (StopDraft) -> Unit) {
    var d by remember { mutableStateOf(draft) }
    AlertDialog(
        onDismissRequest = onDismiss,
        title = { Text(tr("Corriger l'adresse", "Correct the address")) },
        text = {
            Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
                LabeledField(d.customerName.orEmpty(), { d = d.copy(customerName = it.ifBlank { null }) }, tr("Nom", "Name"))
                Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                    LabeledField(d.houseNumber.orEmpty(), { d = d.copy(houseNumber = it.ifBlank { null }) }, "N°", Modifier.weight(1f))
                    LabeledField(d.street.orEmpty(), { d = d.copy(street = it.ifBlank { null }) }, tr("Voie", "Street"), Modifier.weight(3f))
                }
                Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                    LabeledField(d.postcode.orEmpty(), { d = d.copy(postcode = it.filter(Char::isDigit).take(5).ifBlank { null }) }, tr("Code postal", "Postcode"), Modifier.weight(1f))
                    LabeledField(d.city.orEmpty(), { d = d.copy(city = it.ifBlank { null }) }, tr("Ville", "City"), Modifier.weight(2f))
                }
                LabeledField(d.instructions.orEmpty(), { d = d.copy(instructions = it.ifBlank { null }) }, tr("Complément", "Details"))
            }
        },
        confirmButton = { TextButton(onClick = { onSave(d.copy(uncertainties = emptyList())) }) { Text(tr("Valider", "Save")) } },
        dismissButton = { TextButton(onClick = onDismiss) { Text(tr("Annuler", "Cancel")) } },
    )
}

/** Aperçu CameraX avec capture photo et/ou analyse d'images. */
@Composable
fun CameraPreview(modifier: Modifier, capture: ImageCapture? = null, analyzer: ImageAnalysis.Analyzer? = null) {
    val context = LocalContext.current
    val owner = LocalLifecycleOwner.current
    val executor = remember { Executors.newSingleThreadExecutor() }
    DisposableEffect(Unit) { onDispose { executor.shutdown(); runCatching { ProcessCameraProvider.getInstance(context).get().unbindAll() } } }
    AndroidView(modifier = modifier, factory = { ctx ->
        val view = PreviewView(ctx)
        val future = ProcessCameraProvider.getInstance(ctx)
        future.addListener({
            val provider = future.get()
            val preview = Preview.Builder().build().also { it.surfaceProvider = view.surfaceProvider }
            val useCases = buildList {
                add(preview)
                capture?.let { add(it) }
                analyzer?.let { add(ImageAnalysis.Builder().setBackpressureStrategy(ImageAnalysis.STRATEGY_KEEP_ONLY_LATEST).build().also { a -> a.setAnalyzer(executor, it) }) }
            }
            runCatching {
                provider.unbindAll()
                provider.bindToLifecycle(owner, CameraSelector.DEFAULT_BACK_CAMERA, *useCases.toTypedArray())
            }.onFailure { Toast.makeText(ctx, "Caméra indisponible : ${it.message}", Toast.LENGTH_LONG).show() }
        }, ContextCompat.getMainExecutor(ctx))
        view
    })
}

// ============================================================ Écran 9 : lecteur de codes-barres

enum class BarcodeMode(val label: String) { FIND("Retrouver un colis"), LOAD("Vérification du chargement"), ASSIGN("Associer à une livraison"), DELIVER("Confirmer le bon colis") }

data class ScanEvent(val code: String, val text: String, val ok: Boolean, val stop: StopEntity? = null)

@HiltViewModel
class BarcodeViewModel @Inject constructor(private val repo: TourRepository, private val haptics: Haptics) : ViewModel() {
    val events = MutableStateFlow<List<ScanEvent>>(emptyList())
    private val seen = HashSet<String>()
    private var last = "" to 0L
    var tour: TourWithStops? = null

    fun load(tourId: String?) = viewModelScope.launch { tour = tourId?.let { repo.getTour(it) } }

    fun onCode(code: String, format: String, mode: BarcodeMode, tourId: String?, stopId: String?) {
        val now = System.currentTimeMillis()
        if (last.first == code && now - last.second < 2500) return
        last = code to now
        viewModelScope.launch {
            val duplicateScan = !seen.add(code)
            val parcel = repo.findParcel(tourId, code)
            val stop = parcel?.let { repo.getStop(it.stopId) }
            val number = stop?.let { s -> tour?.ordered?.indexOfFirst { it.id == s.id }?.plus(1) }
            val ev = when (mode) {
                BarcodeMode.FIND -> if (stop != null) ScanEvent(code, "Arrêt ${number ?: "?"} — ${stop.title}", true, stop)
                    else ScanEvent(code, "Code inconnu : aucune livraison associée. Un code-barres ne contient pas forcément l'adresse ; associez-le à une livraison ou importez les données du transporteur.", false)
                BarcodeMode.LOAD -> when {
                    parcel == null -> ScanEvent(code, "Colis absent de cette tournée.", false)
                    parcel.loaded || duplicateScan -> ScanEvent(code, "Déjà scanné : ${stop?.title}", false, stop)
                    else -> { repo.markParcelLoaded(parcel); ScanEvent(code, "Chargé — arrêt ${number ?: "?"} · ${stop?.vehicleZone?.label}", true, stop) }
                }
                BarcodeMode.ASSIGN -> when {
                    stopId == null -> ScanEvent(code, "Aucune livraison sélectionnée.", false)
                    parcel != null && parcel.stopId != stopId -> ScanEvent(code, "Ce code est déjà associé à « ${stop?.title} ».", false, stop)
                    parcel != null -> ScanEvent(code, "Déjà associé à cette livraison.", false, stop)
                    else -> { repo.addParcel(stopId, code, format); ScanEvent(code, "Code associé à la livraison.", true) }
                }
                BarcodeMode.DELIVER -> when {
                    parcel == null -> ScanEvent(code, "Colis inconnu dans cette tournée.", false)
                    parcel.stopId != stopId -> ScanEvent(code, "Attention : ce colis appartient à l'arrêt ${number ?: "?"} (${stop?.title}).", false, stop)
                    parcel.deliveredScan -> ScanEvent(code, "Déjà scanné à la livraison.", false, stop)
                    else -> { repo.markParcelDeliveredScan(parcel); ScanEvent(code, "Bon colis pour cette livraison.", true, stop) }
                }
            }
            haptics.tick(strong = !ev.ok)
            events.value = listOf(ev) + events.value.take(30)
        }
    }
}

@Composable
@androidx.annotation.OptIn(androidx.camera.core.ExperimentalGetImage::class)
fun BarcodeScreen(tourId: String?, mode: String, stopId: String?, nav: NavHostController, vm: BarcodeViewModel = hiltViewModel()) {
    val m = runCatching { BarcodeMode.valueOf(mode) }.getOrDefault(BarcodeMode.FIND)
    var camera by remember { mutableStateOf(false) }
    val events by vm.events.collectAsStateWithLifecycle()
    val camPerm = rememberPermissionLauncher(android.Manifest.permission.CAMERA) { camera = it }
    LaunchedEffect(Unit) { vm.load(tourId); camPerm() }
    val scanner = remember {
        BarcodeScanning.getClient(
            BarcodeScannerOptions.Builder().setBarcodeFormats(
                Barcode.FORMAT_CODE_128, Barcode.FORMAT_CODE_39, Barcode.FORMAT_EAN_13, Barcode.FORMAT_QR_CODE, Barcode.FORMAT_DATA_MATRIX, Barcode.FORMAT_PDF417,
            ).build(),
        )
    }
    val analyzer = remember {
        ImageAnalysis.Analyzer { proxy ->
            val media = proxy.image
            if (media == null) { proxy.close(); return@Analyzer }
            scanner.process(InputImage.fromMediaImage(media, proxy.imageInfo.rotationDegrees))
                .addOnSuccessListener { codes -> codes.firstOrNull { it.rawValue != null }?.let { vm.onCode(it.rawValue!!, formatName(it.format), m, tourId, stopId) } }
                .addOnCompleteListener { proxy.close() }
        }
    }
    Scaffold(topBar = { LivareoTopBar(m.label, onBack = { nav.popBackStack() }) }) { pad ->
        Column(Modifier.padding(pad).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            if (camera) Box(Modifier.fillMaxWidth().height(300.dp)) {
                CameraPreview(Modifier.fillMaxSize(), analyzer = analyzer)
                Box(Modifier.align(Alignment.Center).fillMaxWidth(0.8f).height(120.dp).border(3.dp, Color.White, MaterialTheme.shapes.medium))
            } else InfoBanner(tr("Autorisez la caméra pour scanner les codes-barres.", "Allow the camera to scan barcodes."), kind = BannerKind.WARNING)
            if (m == BarcodeMode.LOAD) LoadProgress(vm)
            LazyColumn(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                itemsIndexed(events) { _, e ->
                    SectionCard(onClick = e.stop?.let { s -> { nav.navigate(Routes.StopDetail(s.id)) } }) {
                        Text(e.code, style = MaterialTheme.typography.labelLarge)
                        Text(e.text, color = if (e.ok) LocalStatusColors.current.success else LocalStatusColors.current.danger)
                    }
                }
            }
        }
    }
}

@Composable
private fun LoadProgress(vm: BarcodeViewModel) {
    val events by vm.events.collectAsStateWithLifecycle()
    val total = vm.tour?.stops?.sumOf { it.parcelCount } ?: 0
    Text(tr("Colis chargés pendant cette session : ${events.count { it.ok }} (tournée : $total colis)", "Parcels loaded this session: ${events.count { it.ok }} (route: $total)"), style = MaterialTheme.typography.titleSmall)
}

private fun formatName(f: Int) = when (f) {
    Barcode.FORMAT_CODE_128 -> "CODE_128"; Barcode.FORMAT_CODE_39 -> "CODE_39"; Barcode.FORMAT_EAN_13 -> "EAN_13"
    Barcode.FORMAT_QR_CODE -> "QR_CODE"; Barcode.FORMAT_DATA_MATRIX -> "DATA_MATRIX"; Barcode.FORMAT_PDF417 -> "PDF417"; else -> "AUTRE"
}

@Suppress("unused") private val keep = listOf(Icons.Filled.Inventory2)
@Suppress("unused") private fun ctx(c: Context) = c
