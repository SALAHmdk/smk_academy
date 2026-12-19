package com.smktech.livareo.ui.screens

import android.content.ClipboardManager
import android.net.Uri
import android.widget.Toast
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.rememberScrollState
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.ContentPaste
import androidx.compose.material.icons.filled.Download
import androidx.compose.material.icons.filled.UploadFile
import com.smktech.livareo.ui.components.Button
import androidx.compose.material3.Checkbox
import androidx.compose.material3.DropdownMenu
import androidx.compose.material3.DropdownMenuItem
import androidx.compose.material3.Icon
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import com.smktech.livareo.ui.components.OutlinedButton
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import com.smktech.livareo.ui.components.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.lifecycle.ViewModel
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewModelScope
import androidx.navigation.NavHostController
import com.smktech.livareo.data.files.FileExporter
import com.smktech.livareo.data.files.FileImporter
import com.smktech.livareo.data.files.ImportedContent
import com.smktech.livareo.data.remote.GeocodeVerdict
import com.smktech.livareo.data.remote.GeocodingService
import com.smktech.livareo.data.repo.SettingsRepository
import com.smktech.livareo.data.repo.TourRepository
import com.smktech.livareo.domain.model.GeocodeQuality
import com.smktech.livareo.domain.model.Priority
import com.smktech.livareo.domain.model.TimeWindow
import com.smktech.livareo.domain.model.TimeWindowKind
import com.smktech.livareo.domain.parsing.AddressExtractor
import com.smktech.livareo.domain.parsing.DuplicateCandidate
import com.smktech.livareo.domain.parsing.DuplicateDetector
import com.smktech.livareo.domain.parsing.DuplicateKind
import com.smktech.livareo.domain.parsing.FrenchText
import com.smktech.livareo.domain.parsing.ImportField
import com.smktech.livareo.domain.parsing.StopDraft
import com.smktech.livareo.domain.parsing.Table
import com.smktech.livareo.domain.parsing.VoiceCommandParser
import com.smktech.livareo.ui.components.BannerKind
import com.smktech.livareo.ui.components.InfoBanner
import com.smktech.livareo.ui.components.LivareoTopBar
import com.smktech.livareo.ui.components.SectionCard
import com.smktech.livareo.ui.components.tr
import com.smktech.livareo.ui.navigation.Routes
import com.smktech.livareo.ui.navigation.ShareInbox
import com.smktech.livareo.ui.theme.LocalStatusColors
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.Job
import kotlinx.coroutines.async
import kotlinx.coroutines.awaitAll
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.launch
import kotlinx.coroutines.sync.Semaphore
import kotlinx.coroutines.sync.withPermit
import kotlinx.coroutines.withContext
import javax.inject.Inject

data class ImportRow(val line: Int, val draft: StopDraft, val selected: Boolean = true, val verdict: GeocodeVerdict? = null, val error: String? = null, val duplicate: DuplicateKind? = null)

enum class ImportStep { SOURCE, MAPPING, REVIEW }

@HiltViewModel
class ImportViewModel @Inject constructor(
    private val importer: FileImporter,
    private val exporter: FileExporter,
    private val geocoding: GeocodingService,
    private val repo: TourRepository,
    private val settings: SettingsRepository,
) : ViewModel() {
    val step = MutableStateFlow(ImportStep.SOURCE)
    val fileName = MutableStateFlow<String?>(null)
    val table = MutableStateFlow<Table?>(null)
    val mapping = MutableStateFlow<List<ImportField>>(emptyList())
    val rows = MutableStateFlow<List<ImportRow>>(emptyList())
    val progress = MutableStateFlow<Pair<Int, Int>?>(null)
    val message = MutableStateFlow<String?>(null)
    private var geocodeJob: Job? = null

    fun open(uri: Uri) = viewModelScope.launch {
        progress.value = 0 to 1
        runCatching { importer.read(uri) }.onSuccess { load(it) }.onFailure { message.value = "Fichier illisible : ${it.message}" }
        progress.value = null
    }

    fun openText(text: String, name: String) = load(ImportedContent.Text(text, name, false))

    private fun load(c: ImportedContent) {
        when (c) {
            is ImportedContent.Tabular -> {
                fileName.value = c.fileName
                table.value = c.table
                mapping.value = ImportField.guess(c.table.headers)
                step.value = ImportStep.MAPPING
                if (c.table.rows.isEmpty()) message.value = "Le fichier ne contient aucune ligne de données."
            }
            is ImportedContent.Text -> {
                fileName.value = c.fileName
                val extracted = AddressExtractor.extract(c.text).filter { !it.isSender }
                val drafts = if (extracted.isNotEmpty()) extracted.map { it.draft }
                // Liste simple : une adresse par ligne.
                else c.text.lines().map { it.trim() }.filter { it.length > 5 && it.any(Char::isDigit) }.map { VoiceCommandParser.parseAddress(it) }
                rows.value = drafts.mapIndexed { i, d -> ImportRow(i + 1, d) }
                step.value = ImportStep.REVIEW
                if (drafts.isEmpty()) message.value = "Aucune adresse détectée dans ce texte."
                review()
            }
        }
    }

    fun setMapping(i: Int, f: ImportField) { mapping.value = mapping.value.toMutableList().also { it[i] = f } }

    fun applyMapping() = viewModelScope.launch {
        val t = table.value ?: return@launch
        val map = mapping.value
        if (ImportField.ADDRESS !in map && ImportField.CITY !in map && ImportField.POSTCODE !in map) {
            message.value = "Associez au moins une colonne « Adresse complète »."; return@launch
        }
        val built = withContext(Dispatchers.Default) {
            t.rows.mapIndexed { idx, r -> buildRow(idx + 2, r, map) }
        }
        rows.value = built
        step.value = ImportStep.REVIEW
        review()
    }

    private fun buildRow(line: Int, r: List<String>, map: List<ImportField>): ImportRow {
        fun v(f: ImportField) = map.indexOf(f).takeIf { it >= 0 }?.let { r.getOrNull(it)?.trim() }?.ifBlank { null }
        val addr = v(ImportField.ADDRESS)
        val parsed = addr?.let { VoiceCommandParser.parseAddress(it) } ?: StopDraft()
        val ws = v(ImportField.WINDOW_START)?.let(TimeWindow::parseHm)
        val we = v(ImportField.WINDOW_END)?.let(TimeWindow::parseHm)
        val prio = v(ImportField.PRIORITY)?.let { p ->
            val c = FrenchText.canonical(p)
            when { c.startsWith("urg") || c == "2" -> Priority.URGENT; c.startsWith("ele") || c.startsWith("haut") || c.startsWith("high") || c == "1" -> Priority.HIGH; else -> Priority.NORMAL }
        } ?: Priority.NORMAL
        val draft = StopDraft(
            customerName = v(ImportField.NAME),
            houseNumber = v(ImportField.HOUSE_NUMBER) ?: parsed.houseNumber,
            street = parsed.street ?: addr,
            postcode = v(ImportField.POSTCODE)?.filter(Char::isDigit)?.padStart(5, '0') ?: parsed.postcode,
            city = v(ImportField.CITY) ?: parsed.city,
            phone = v(ImportField.PHONE), priority = prio,
            windowKind = when { ws != null && we != null -> TimeWindowKind.BETWEEN; we != null -> TimeWindowKind.BEFORE; ws != null -> TimeWindowKind.AFTER; else -> TimeWindowKind.NONE },
            windowStartMin = ws, windowEndMin = we,
            parcelCount = v(ImportField.PARCEL_COUNT)?.filter(Char::isDigit)?.toIntOrNull(),
            parcelRef = v(ImportField.PARCEL_REF), instructions = v(ImportField.INSTRUCTIONS),
            accessCode = v(ImportField.ACCESS_CODE), building = v(ImportField.BUILDING), floor = v(ImportField.FLOOR), apartment = v(ImportField.APARTMENT),
        )
        val error = when {
            draft.addressQuery.isBlank() -> "Adresse vide"
            (v(ImportField.WINDOW_START) != null && ws == null) || (v(ImportField.WINDOW_END) != null && we == null) -> "Heure illisible (format attendu 10:30)"
            ws != null && we != null && ws > we -> "Créneau incohérent"
            else -> null
        }
        return ImportRow(line, draft, selected = error == null, error = error)
    }

    private fun review() {
        val list = rows.value
        val groups = DuplicateDetector.detect(list.mapIndexed { i, r -> DuplicateCandidate(i.toString(), r.draft.customerName, r.draft.addressQuery, r.draft.parcelRef) })
        rows.value = list.mapIndexed { i, r -> r.copy(duplicate = groups.firstOrNull { i.toString() in it.ids }?.kind) }
        geocodeAll()
    }

    /** Géocodage en arrière-plan (4 requêtes simultanées), annulable, sans bloquer l'interface. */
    private fun geocodeAll() {
        geocodeJob?.cancel()
        geocodeJob = viewModelScope.launch {
            val list = rows.value
            val sem = Semaphore(4)
            var done = 0
            progress.value = 0 to list.size
            var offline = false
            list.indices.map { i ->
                async {
                    sem.withPermit {
                        val r = rows.value[i]
                        if (r.error == null && r.verdict == null && !offline) {
                            val v = runCatching { geocoding.verify(r.draft.addressQuery) }.getOrNull()
                            if (v == null) offline = true
                            rows.value = rows.value.toMutableList().also { it[i] = it[i].copy(verdict = v) }
                        }
                        done++
                        progress.value = done to list.size
                    }
                }
            }.awaitAll()
            progress.value = null
            if (offline) message.value = "Géocodage interrompu (hors connexion) : les adresses seront importées « à valider »."
        }
    }

    fun cancelGeocoding() { geocodeJob?.cancel(); progress.value = null }
    fun toggle(i: Int, v: Boolean) { rows.value = rows.value.toMutableList().also { it[i] = it[i].copy(selected = v) } }
    fun edit(i: Int, d: StopDraft) {
        rows.value = rows.value.toMutableList().also { it[i] = it[i].copy(draft = d, verdict = null, error = null) }
        viewModelScope.launch {
            val v = runCatching { geocoding.verify(d.addressQuery) }.getOrNull()
            rows.value = rows.value.toMutableList().also { it[i] = it[i].copy(verdict = v) }
        }
    }

    fun import(tourId: String, onDone: (Int) -> Unit) = viewModelScope.launch {
        val service = settings.current().defaultServiceMin
        val stops = rows.value.filter { it.selected && it.error == null }.map { r ->
            val c = r.verdict?.confident
            r.draft.toStop(tourId, c, service, when { c != null -> GeocodeQuality.VALIDATED; r.verdict == null -> GeocodeQuality.PENDING; else -> GeocodeQuality.APPROXIMATE })
        }
        stops.chunked(200).forEach { repo.saveStops(it, "Import ${fileName.value.orEmpty()}") }
        ShareInbox.uris.value = emptyList(); ShareInbox.text.value = null
        onDone(stops.size)
    }

    fun templateIntent(xlsx: Boolean) = exporter.shareIntent(exporter.template(xlsx), if (xlsx) "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet" else "text/csv")
}

/** Écran 10 : importation de fichiers. */
@Composable
fun ImportScreen(tourId: String?, shared: Boolean, nav: NavHostController, vm: ImportViewModel = hiltViewModel()) {
    val context = LocalContext.current
    var target by remember { mutableStateOf(tourId) }
    val step by vm.step.collectAsStateWithLifecycle()
    val table by vm.table.collectAsStateWithLifecycle()
    val mapping by vm.mapping.collectAsStateWithLifecycle()
    val rows by vm.rows.collectAsStateWithLifecycle()
    val progress by vm.progress.collectAsStateWithLifecycle()
    val message by vm.message.collectAsStateWithLifecycle()
    val name by vm.fileName.collectAsStateWithLifecycle()
    var editing by remember { mutableStateOf<Int?>(null) }
    val picker = rememberLauncherForActivityResult(ActivityResultContracts.OpenDocument()) { it?.let(vm::open) }
    LaunchedEffect(shared) {
        if (shared) {
            ShareInbox.uris.value.firstOrNull()?.let { vm.open(it) } ?: ShareInbox.text.value?.let { vm.openText(it, "Texte partagé") }
            ShareInbox.uris.value = emptyList(); ShareInbox.text.value = null
        }
    }
    LaunchedEffect(message) { message?.let { Toast.makeText(context, it, Toast.LENGTH_LONG).show(); vm.message.value = null } }
    Scaffold(topBar = { LivareoTopBar(tr("Importer des adresses", "Import addresses"), onBack = { nav.popBackStack() }) }) { pad ->
        LazyColumn(Modifier.padding(pad), contentPadding = PaddingValues(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            if (tourId == null) item { TourPicker(target, { target = it }) }
            progress?.let { (d, t) ->
                item {
                    Column {
                        LinearProgressIndicator(progress = { if (t == 0) 0f else d / t.toFloat() }, modifier = Modifier.fillMaxWidth())
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            Text(tr("Vérification des adresses : $d / $t", "Checking addresses: $d / $t"), Modifier.weight(1f), style = MaterialTheme.typography.labelMedium)
                            TextButton(onClick = vm::cancelGeocoding) { Text(tr("Interrompre", "Stop")) }
                        }
                    }
                }
            }
            when (step) {
                ImportStep.SOURCE -> {
                    item {
                        SectionCard(title = tr("Source", "Source")) {
                            Button(onClick = { picker.launch(arrayOf("text/*", "application/pdf", "image/*", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", "application/octet-stream")) }, Modifier.fillMaxWidth()) {
                                Icon(Icons.Filled.UploadFile, null); Text(tr(" Choisir un fichier (CSV, XLSX, PDF, TXT, JPEG, PNG)", " Choose a file"))
                            }
                            OutlinedButton(onClick = {
                                val cm = context.getSystemService(ClipboardManager::class.java)
                                val text = cm.primaryClip?.getItemAt(0)?.coerceToText(context)?.toString()
                                if (text.isNullOrBlank()) Toast.makeText(context, "Presse-papiers vide.", Toast.LENGTH_SHORT).show() else vm.openText(text, "Presse-papiers")
                            }, Modifier.fillMaxWidth()) { Icon(Icons.Filled.ContentPaste, null); Text(tr(" Coller depuis le presse-papiers", " Paste from clipboard")) }
                        }
                    }
                    item {
                        SectionCard(title = tr("Modèle prêt à remplir", "Ready-to-fill template")) {
                            Text(tr("Colonnes : nom, adresse, code postal, ville, téléphone, priorité, créneau, colis, référence, instructions.", "Columns: name, address, postcode, city, phone, priority, time window, parcels, reference, instructions."), style = MaterialTheme.typography.bodySmall)
                            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                                OutlinedButton(onClick = { context.startActivity(vm.templateIntent(true)) }, Modifier.weight(1f)) { Icon(Icons.Filled.Download, null); Text(" XLSX") }
                                OutlinedButton(onClick = { context.startActivity(vm.templateIntent(false)) }, Modifier.weight(1f)) { Icon(Icons.Filled.Download, null); Text(" CSV") }
                            }
                        }
                    }
                    item { InfoBanner(tr("Astuce : depuis votre messagerie ou votre gestionnaire de fichiers, utilisez « Partager > Livaréo » pour envoyer directement un document.", "Tip: use Share > Livaréo from another app.")) }
                }
                ImportStep.MAPPING -> {
                    val t = table ?: return@LazyColumn
                    item { Text("${name.orEmpty()} — ${t.rows.size} " + tr("ligne(s)", "row(s)"), style = MaterialTheme.typography.titleMedium) }
                    item { Text(tr("Associez chaque colonne à un champ Livaréo :", "Map each column to a Livaréo field:")) }
                    itemsIndexed(t.headers) { i, h ->
                        var open by remember { mutableStateOf(false) }
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            Column(Modifier.weight(1f)) {
                                Text(h.ifBlank { tr("Colonne ${i + 1}", "Column ${i + 1}") }, style = MaterialTheme.typography.titleSmall)
                                Text(t.rows.take(2).joinToString(" | ") { it.getOrNull(i).orEmpty() }.take(60), style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                            }
                            Box {
                                OutlinedButton(onClick = { open = true }) { Text(mapping.getOrNull(i)?.label ?: "") }
                                DropdownMenu(open, { open = false }) {
                                    ImportField.entries.forEach { f -> DropdownMenuItem(text = { Text(f.label) }, onClick = { vm.setMapping(i, f); open = false }) }
                                }
                            }
                        }
                    }
                    item {
                        Text(tr("Aperçu", "Preview"), style = MaterialTheme.typography.titleSmall)
                        Column(Modifier.horizontalScroll(rememberScrollState())) {
                            (listOf(t.headers) + t.rows.take(8)).forEach { r -> Row { r.forEach { c -> Text(c.take(24), Modifier.width(140.dp).padding(2.dp), style = MaterialTheme.typography.bodySmall) } } }
                        }
                    }
                    item { Button(onClick = vm::applyMapping, Modifier.fillMaxWidth().height(52.dp)) { Text(tr("Continuer", "Continue")) } }
                }
                ImportStep.REVIEW -> {
                    val errors = rows.count { it.error != null }
                    item {
                        Text(tr("${rows.size} ligne(s) · ${rows.count { it.verdict?.confident != null }} vérifiée(s) · $errors en erreur", "${rows.size} rows · $errors errors"), style = MaterialTheme.typography.titleMedium)
                        if (rows.any { it.verdict != null && it.verdict.confident == null }) InfoBanner(tr("Les adresses ambiguës ou incomplètes seront importées « à vérifier » : aucune n'est corrigée sans votre accord.", "Ambiguous addresses will be imported as “to check”."), kind = BannerKind.WARNING)
                    }
                    itemsIndexed(rows, key = { _, r -> r.line }) { i, r ->
                        val status = LocalStatusColors.current
                        SectionCard(onClick = { editing = i }) {
                            Row(verticalAlignment = Alignment.Top) {
                                Checkbox(r.selected, { vm.toggle(i, it) }, enabled = r.error == null)
                                Column(Modifier.weight(1f)) {
                                    Text(tr("Ligne ${r.line}", "Row ${r.line}") + (r.draft.customerName?.let { " · $it" } ?: ""), style = MaterialTheme.typography.labelMedium)
                                    Text(r.draft.addressQuery.ifBlank { "—" })
                                    r.error?.let { Text("✕ $it", color = status.danger, style = MaterialTheme.typography.labelMedium) }
                                    when {
                                        r.verdict?.confident != null -> Text("✓ " + r.verdict.confident.label, color = status.success, style = MaterialTheme.typography.labelMedium)
                                        r.verdict != null -> Text("⚠ " + (r.verdict.message ?: ""), color = status.warning, style = MaterialTheme.typography.labelMedium)
                                    }
                                    r.duplicate?.let { Text("⧉ " + it.label, color = if (it == DuplicateKind.SAME_ADDRESS) MaterialTheme.colorScheme.primary else status.danger, style = MaterialTheme.typography.labelMedium) }
                                }
                            }
                        }
                    }
                    item {
                        Button(onClick = {
                            val t = target ?: return@Button Toast.makeText(context, "Choisissez une tournée.", Toast.LENGTH_SHORT).show()
                            vm.import(t) { n -> Toast.makeText(context, "$n livraison(s) importée(s).", Toast.LENGTH_SHORT).show(); nav.popBackStack(); nav.navigate(Routes.TourDetail(t)) }
                        }, Modifier.fillMaxWidth().height(56.dp), enabled = target != null && rows.any { it.selected && it.error == null }) {
                            Text(tr("Importer ${rows.count { it.selected && it.error == null }} livraison(s)", "Import ${rows.count { it.selected && it.error == null }} deliveries"))
                        }
                    }
                }
            }
        }
    }
    editing?.let { i -> rows.getOrNull(i)?.let { r -> DraftEditDialog(r.draft, { editing = null }) { vm.edit(i, it); editing = null } } }
}
