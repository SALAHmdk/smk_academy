package com.smktech.livareo.ui.screens

import androidx.compose.foundation.selection.selectable
import androidx.compose.ui.semantics.Role
import android.content.Context
import android.widget.Toast
import androidx.compose.foundation.ExperimentalFoundationApi
import androidx.compose.foundation.combinedClickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.material.icons.filled.CheckCircle
import androidx.compose.material.icons.filled.Tune
import androidx.compose.material.icons.filled.Traffic
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Add
import androidx.compose.material.icons.filled.Archive
import androidx.compose.material.icons.filled.ArrowDownward
import androidx.compose.material.icons.filled.ArrowUpward
import androidx.compose.material.icons.filled.AutoAwesome
import androidx.compose.material.icons.filled.ContentCopy
import androidx.compose.material.icons.filled.Delete
import androidx.compose.material.icons.filled.Edit
import androidx.compose.material.icons.filled.EditLocationAlt
import androidx.compose.material.icons.filled.Inventory2
import androidx.compose.material.icons.filled.LocalShipping
import androidx.compose.material.icons.filled.Lock
import androidx.compose.material.icons.filled.Map
import androidx.compose.material.icons.filled.Mic
import androidx.compose.material.icons.filled.MoreVert
import androidx.compose.material.icons.filled.Pause
import androidx.compose.material.icons.filled.PlayArrow
import androidx.compose.material.icons.filled.QrCodeScanner
import androidx.compose.material.icons.filled.Route
import androidx.compose.material.icons.filled.Share
import androidx.compose.material.icons.filled.SwapVert
import androidx.compose.material.icons.filled.Unarchive
import androidx.compose.material.icons.filled.UploadFile
import androidx.compose.material.icons.filled.Warning
import androidx.compose.material.icons.filled.DocumentScanner
import androidx.compose.material.icons.filled.FactCheck
import com.smktech.livareo.ui.components.AssistChip
import com.smktech.livareo.ui.components.Button
import androidx.compose.material3.DatePicker
import androidx.compose.material3.DatePickerDialog
import androidx.compose.material3.DropdownMenu
import androidx.compose.material3.DropdownMenuItem
import com.smktech.livareo.ui.components.ExtendedFloatingActionButton
import com.smktech.livareo.ui.components.FilterChip
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.ModalBottomSheet
import com.smktech.livareo.ui.components.OutlinedButton
import androidx.compose.material3.PrimaryTabRow
import androidx.compose.material3.Scaffold
import com.smktech.livareo.ui.components.Switch
import androidx.compose.material3.Tab
import androidx.compose.material3.Text
import com.smktech.livareo.ui.components.TextButton
import androidx.compose.material3.TimePicker
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.rememberDatePickerState
import androidx.compose.material3.rememberTimePickerState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.lifecycle.SavedStateHandle
import androidx.lifecycle.ViewModel
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewModelScope
import androidx.navigation.NavHostController
import com.smktech.livareo.data.db.PlaceEntity
import com.smktech.livareo.data.db.StopEntity
import com.smktech.livareo.data.db.TourEntity
import com.smktech.livareo.data.db.TourWithStops
import com.smktech.livareo.data.db.toLocalTimeText
import com.smktech.livareo.data.files.FileExporter
import com.smktech.livareo.data.files.formatDate
import com.smktech.livareo.data.remote.GeocodingService
import com.smktech.livareo.data.repo.SettingsRepository
import com.smktech.livareo.data.repo.TourRepository
import com.smktech.livareo.domain.model.EndMode
import com.smktech.livareo.domain.model.GeocodeQuality
import com.smktech.livareo.domain.model.OptimizationMode
import com.smktech.livareo.domain.model.Priority
import com.smktech.livareo.domain.model.StartMode
import com.smktech.livareo.domain.model.TimeWindow
import com.smktech.livareo.domain.model.TourStatus
import com.smktech.livareo.domain.parsing.DuplicateCandidate
import com.smktech.livareo.domain.parsing.DuplicateDetector
import com.smktech.livareo.domain.parsing.DuplicateKind
import com.smktech.livareo.platform.LocationProvider
import com.smktech.livareo.ui.components.BannerKind
import com.smktech.livareo.ui.components.ConfirmDialog
import com.smktech.livareo.ui.components.EmptyState
import com.smktech.livareo.ui.components.InfoBanner
import com.smktech.livareo.ui.components.LabeledField
import com.smktech.livareo.ui.components.LivareoTopBar
import com.smktech.livareo.ui.components.SectionCard
import com.smktech.livareo.ui.components.StatTile
import com.smktech.livareo.ui.components.StatusChip
import com.smktech.livareo.ui.components.StopNumber
import com.smktech.livareo.ui.components.formatDuration
import com.smktech.livareo.ui.components.formatKm
import com.smktech.livareo.ui.components.statusColor
import com.smktech.livareo.ui.components.tr
import com.smktech.livareo.ui.navigation.Routes
import com.smktech.livareo.ui.theme.LocalStatusColors
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch
import java.time.Instant
import java.time.LocalDate
import java.time.ZoneOffset
import javax.inject.Inject

// ============================================================ Liste des tournées

@HiltViewModel
class ToursViewModel @Inject constructor(private val repo: TourRepository) : ViewModel() {
    val active = repo.observeActiveTours().stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), null)
    val archived = repo.observeArchived().stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())
    val templates = repo.observeTemplates().stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())
    fun archive(id: String, value: Boolean) = viewModelScope.launch { repo.setArchived(id, value) }
    fun delete(id: String) = viewModelScope.launch { repo.deleteTour(id) }
    fun duplicate(id: String, template: Boolean, onDone: (String) -> Unit) = viewModelScope.launch { onDone(repo.duplicate(id, asTemplate = template)) }
}

@Composable
fun ToursScreen(nav: NavHostController, vm: ToursViewModel = hiltViewModel()) {
    var tab by rememberSaveable { mutableIntStateOf(0) }
    val active by vm.active.collectAsStateWithLifecycle()
    val archived by vm.archived.collectAsStateWithLifecycle()
    val templates by vm.templates.collectAsStateWithLifecycle()
    var toDelete by remember { mutableStateOf<TourEntity?>(null) }
    Scaffold(
        topBar = { com.smktech.livareo.ui.components.BrandTopBar(tr("Tournées", "Routes")) },
        floatingActionButton = {
            ExtendedFloatingActionButton(onClick = { nav.navigate(Routes.TourEdit()) }, icon = { Icon(Icons.Filled.Add, null) }, text = { Text(tr("Nouvelle tournée", "New route")) })
        },
    ) { pad ->
        Column(Modifier.padding(pad)) {
            com.smktech.livareo.ui.components.SegmentedControl(
                listOf(tr("En cours", "Current"), tr("Archivées", "Archived"), tr("Modèles", "Templates")), tab, { tab = it },
                Modifier.padding(horizontal = 16.dp, vertical = 8.dp),
            )
            val list = when (tab) { 0 -> active; 1 -> archived; else -> templates }
            if (list == null) {
                Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) { repeat(3) { com.smktech.livareo.ui.components.SkeletonBlock(84.dp) } }
            } else if (list.isEmpty()) {
                EmptyState(
                    Icons.Filled.Route,
                    when (tab) { 0 -> tr("Aucune tournée", "No routes"); 1 -> tr("Aucune archive", "No archives"); else -> tr("Aucun modèle", "No templates") },
                    when (tab) {
                        2 -> tr("Depuis une tournée, choisissez « Enregistrer comme modèle » pour vos tournées récurrentes.", "Save a route as a template for recurring routes.")
                        else -> tr("Appuyez sur « Nouvelle tournée » pour commencer.", "Tap “New route” to start.")
                    },
                )
            } else {
                LazyColumn(contentPadding = PaddingValues(16.dp, 16.dp, 16.dp, 96.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
                    items(list, key = { it.tour.id }) { tw ->
                        TourCard(
                            tw,
                            onOpen = {
                                if (tab == 2) nav.navigate(Routes.TourEdit(fromTemplate = tw.tour.id)) else nav.navigate(Routes.TourDetail(tw.tour.id))
                            },
                            menu = { close ->
                                DropdownMenuItem(text = { Text(tr("Dupliquer", "Duplicate")) }, leadingIcon = { Icon(Icons.Filled.ContentCopy, null) },
                                    onClick = { close(); vm.duplicate(tw.tour.id, false) { nav.navigate(Routes.TourDetail(it)) } })
                                if (tab != 2) DropdownMenuItem(text = { Text(tr("Enregistrer comme modèle", "Save as template")) }, leadingIcon = { Icon(Icons.Filled.Inventory2, null) },
                                    onClick = { close(); vm.duplicate(tw.tour.id, true) {} })
                                if (tab == 2) DropdownMenuItem(text = { Text(tr("Modifier le modèle", "Edit template")) }, leadingIcon = { Icon(Icons.Filled.Edit, null) },
                                    onClick = { close(); nav.navigate(Routes.TourDetail(tw.tour.id)) })
                                if (tab == 0) DropdownMenuItem(text = { Text(tr("Archiver", "Archive")) }, leadingIcon = { Icon(Icons.Filled.Archive, null) },
                                    onClick = { close(); vm.archive(tw.tour.id, true) })
                                if (tab == 1) DropdownMenuItem(text = { Text(tr("Désarchiver", "Unarchive")) }, leadingIcon = { Icon(Icons.Filled.Unarchive, null) },
                                    onClick = { close(); vm.archive(tw.tour.id, false) })
                                DropdownMenuItem(text = { Text(tr("Supprimer", "Delete")) }, leadingIcon = { Icon(Icons.Filled.Delete, null) },
                                    onClick = { close(); toDelete = tw.tour })
                            },
                        )
                    }
                }
            }
        }
    }
    toDelete?.let { t ->
        ConfirmDialog(tr("Supprimer la tournée ?", "Delete route?"),
            tr("« ${t.name} », ses arrêts, preuves et historique seront supprimés de cet appareil.", "“${t.name}” and all its data will be deleted."),
            tr("Supprimer", "Delete"), { vm.delete(t.id) }, { toDelete = null }, destructive = true)
    }
}

@OptIn(ExperimentalFoundationApi::class)
@Composable
fun TourCard(tw: TourWithStops, onOpen: () -> Unit, menu: @Composable (close: () -> Unit) -> Unit) {
    var expanded by remember { mutableStateOf(false) }
    SectionCard(onClick = onOpen) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Column(Modifier.weight(1f)) {
                Text(tw.tour.name, style = MaterialTheme.typography.titleMedium, maxLines = 1, overflow = TextOverflow.Ellipsis)
                Text(
                    (if (tw.tour.isTemplate) tr("Modèle", "Template") + (tw.tour.recurrenceDays?.let { " · " + recurrenceText(it) } ?: "")
                    else formatDate(tw.tour.date) + " · " + TimeWindow.fmt(tw.tour.startTimeMin)) + " · ${tw.total} " + tr("arrêts", "stops"),
                    style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant,
                )
            }
            Text(tw.tour.status.label, style = MaterialTheme.typography.labelMedium, color = MaterialTheme.colorScheme.primary)
            Column {
                IconButton(onClick = { expanded = true }) { Icon(Icons.Filled.MoreVert, tr("Actions", "Actions")) }
                DropdownMenu(expanded, onDismissRequest = { expanded = false }) { menu { expanded = false } }
            }
        }
        if (!tw.tour.isTemplate && tw.total > 0) {
            Spacer(Modifier.height(8.dp))
            LinearProgressIndicator(progress = { tw.progress }, Modifier.fillMaxWidth(), color = LocalStatusColors.current.success)
            Spacer(Modifier.height(4.dp))
            Text("${tw.done} " + tr("livrées", "delivered") + " · ${tw.failed} " + tr("échecs", "failed") + " · ${tw.remaining} " + tr("restantes", "left"),
                style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
        }
    }
}

private val dayNames = listOf("Lun", "Mar", "Mer", "Jeu", "Ven", "Sam", "Dim")
fun recurrenceText(days: String): String = days.split(",").mapNotNull { it.trim().toIntOrNull()?.let { d -> dayNames.getOrNull(d - 1) } }.joinToString(" ")

// ============================================================ Création / modification

data class TourForm(
    val id: String? = null,
    val name: String = "",
    val date: LocalDate = LocalDate.now(),
    val startMin: Int = 8 * 60,
    val startMode: StartMode = StartMode.GPS,
    val startLabel: String = "",
    val startLat: Double? = null,
    val startLng: Double? = null,
    val endMode: EndMode = EndMode.RETURN_TO_START,
    val endLabel: String = "",
    val endLat: Double? = null,
    val endLng: Double? = null,
    val mode: OptimizationMode = OptimizationMode.BALANCED,
    val breakEnabled: Boolean = false,
    val breakEarliest: Int = 12 * 60,
    val breakLatest: Int = 13 * 60 + 30,
    val breakDuration: String = "30",
    val capacity: String = "",
    val isTemplate: Boolean = false,
    val recurrence: Set<Int> = emptySet(),
    val base: TourEntity? = null,
    val fromTemplate: String? = null,
)

@HiltViewModel
class TourEditViewModel @Inject constructor(
    private val repo: TourRepository,
    private val settings: SettingsRepository,
    private val location: LocationProvider,
) : ViewModel() {
    val form = MutableStateFlow(TourForm())
    val places = repo.observePlaces().stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())
    val error = MutableStateFlow<String?>(null)
    private var loaded = false

    fun load(tourId: String?, fromTemplate: String?) {
        if (loaded) return
        loaded = true
        viewModelScope.launch {
            val s = settings.current()
            val src = (tourId ?: fromTemplate)?.let { repo.getTour(it)?.tour }
            form.value = if (src == null) TourForm(name = "Tournée du " + formatDate(LocalDate.now()).lowercase(), mode = s.defaultMode)
            else TourForm(
                id = if (fromTemplate != null) null else src.id,
                name = if (fromTemplate != null) src.name.removeSuffix(" (modèle)") + " — " + formatDate(LocalDate.now()) else src.name,
                date = if (fromTemplate != null) LocalDate.now() else src.date, startMin = src.startTimeMin, startMode = src.startMode,
                startLabel = src.startLabel.orEmpty(), startLat = src.startLat, startLng = src.startLng,
                endMode = src.endMode, endLabel = src.endLabel.orEmpty(), endLat = src.endLat, endLng = src.endLng,
                mode = src.optimizationMode, breakEnabled = src.breakEarliestMin != null,
                breakEarliest = src.breakEarliestMin ?: 12 * 60, breakLatest = src.breakLatestMin ?: (13 * 60 + 30),
                breakDuration = (src.breakDurationMin ?: 30).toString(), capacity = src.capacity?.toString().orEmpty(),
                isTemplate = src.isTemplate && fromTemplate == null,
                recurrence = src.recurrenceDays?.split(",")?.mapNotNull { it.trim().toIntOrNull() }?.toSet().orEmpty(),
                base = if (fromTemplate != null) null else src, fromTemplate = fromTemplate,
            )
        }
    }

    fun update(f: (TourForm) -> TourForm) { form.value = f(form.value) }

    fun useCurrentLocationAsStart() = viewModelScope.launch {
        val p = location.current()
        if (p == null) error.value = "Position indisponible : vérifiez que la localisation est activée et autorisée."
        else update { it.copy(startMode = StartMode.ADDRESS, startLat = p.lat, startLng = p.lng, startLabel = "Position du %s".format(java.time.LocalTime.now().withNano(0).withSecond(0))) }
    }

    fun saveDepot(label: String) = viewModelScope.launch {
        val f = form.value
        if (f.startLat != null && f.startLng != null) repo.savePlace(PlaceEntity(label = label, address = f.startLabel, lat = f.startLat, lng = f.startLng))
    }

    fun save(onSaved: (String) -> Unit) = viewModelScope.launch {
        val f = form.value
        if (f.name.isBlank()) { error.value = "Donnez un nom à la tournée."; return@launch }
        if (f.startMode != StartMode.GPS && f.startLat == null) { error.value = "Choisissez une adresse de départ ou utilisez la position GPS."; return@launch }
        if (f.endMode == EndMode.CUSTOM_ADDRESS && f.endLat == null) { error.value = "Choisissez l'adresse de fin."; return@launch }
        val base = f.base ?: TourEntity(name = f.name)
        val entity = base.copy(
            name = f.name.trim(), dateEpochDay = f.date.toEpochDay(), startTimeMin = f.startMin, startMode = f.startMode,
            startLabel = f.startLabel.ifBlank { null }, startLat = f.startLat, startLng = f.startLng,
            endMode = f.endMode, endLabel = f.endLabel.ifBlank { null }, endLat = f.endLat, endLng = f.endLng,
            optimizationMode = f.mode,
            breakEarliestMin = if (f.breakEnabled) f.breakEarliest else null,
            breakLatestMin = if (f.breakEnabled) f.breakLatest else null,
            breakDurationMin = if (f.breakEnabled) f.breakDuration.toIntOrNull() ?: 30 else null,
            capacity = f.capacity.toIntOrNull(), isTemplate = f.isTemplate,
            recurrenceDays = f.recurrence.sorted().joinToString(",").ifBlank { null },
        )
        if (f.fromTemplate != null) {
            val id = repo.duplicate(f.fromTemplate, asTemplate = false, date = f.date, name = f.name)
            repo.getTour(id)?.tour?.let { repo.saveTour(entity.copy(id = it.id, createdAt = it.createdAt)) }
            onSaved(id)
        } else onSaved(repo.saveTour(entity))
    }
}

/** Écran 4 : création de tournée. */
@Composable
fun TourEditScreen(tourId: String?, fromTemplate: String?, nav: NavHostController, vm: TourEditViewModel = hiltViewModel()) {
    LaunchedEffect(tourId, fromTemplate) { vm.load(tourId, fromTemplate) }
    val f by vm.form.collectAsStateWithLifecycle()
    val places by vm.places.collectAsStateWithLifecycle()
    val error by vm.error.collectAsStateWithLifecycle()
    var showDate by remember { mutableStateOf(false) }
    var timeTarget by remember { mutableStateOf<String?>(null) }
    val locationPermission = rememberPermissionLauncher(android.Manifest.permission.ACCESS_FINE_LOCATION) { granted ->
        if (granted) vm.useCurrentLocationAsStart()
    }
    Scaffold(topBar = { LivareoTopBar(if (tourId == null) tr("Nouvelle tournée", "New route") else tr("Modifier la tournée", "Edit route"), onBack = { nav.popBackStack() }) }) { pad ->
        Column(Modifier.padding(pad).verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            error?.let { InfoBanner(it, kind = BannerKind.ERROR) }
            LabeledField(f.name, { v -> vm.update { it.copy(name = v) } }, tr("Nom de la tournée", "Route name"))
            Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                OutlinedButton(onClick = { showDate = true }, Modifier.weight(1f)) { Text(formatDate(f.date)) }
                OutlinedButton(onClick = { timeTarget = "start" }, Modifier.weight(1f)) { Text(tr("Départ ", "Start ") + TimeWindow.fmt(f.startMin)) }
            }
            SectionCard(title = tr("Point de départ", "Start point")) {
                FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    StartMode.entries.forEach { m ->
                        FilterChip(selected = f.startMode == m, onClick = { vm.update { it.copy(startMode = m) } }, label = { Text(m.label) })
                    }
                }
                Spacer(Modifier.height(8.dp))
                when (f.startMode) {
                    StartMode.GPS -> {
                        Text(tr("La position actuelle sera lue au moment de l'optimisation.", "Your current position will be read when optimising."), style = MaterialTheme.typography.bodySmall)
                        TextButton(onClick = { locationPermission() }) { Text(tr("Figer ma position actuelle comme départ", "Use my current position now")) }
                    }
                    StartMode.ADDRESS -> {
                        AddressSearchField(tr("Adresse de départ", "Start address"), onPick = { c ->
                            vm.update { it.copy(startLabel = c.label, startLat = c.lat, startLng = c.lng) }
                        }, initial = f.startLabel, key = "start")
                        if (f.startLat != null) TextButton(onClick = { vm.saveDepot(f.startLabel.take(40)) }) { Text(tr("Enregistrer comme dépôt", "Save as depot")) }
                    }
                    StartMode.DEPOT -> {
                        if (places.isEmpty()) Text(tr("Aucun dépôt enregistré. Choisissez « Adresse » puis « Enregistrer comme dépôt ».", "No depot saved yet."), style = MaterialTheme.typography.bodySmall)
                        places.forEach { p ->
                            FilterChip(selected = f.startLat == p.lat && f.startLng == p.lng, onClick = {
                                vm.update { it.copy(startLabel = p.label + " — " + p.address, startLat = p.lat, startLng = p.lng) }
                            }, label = { Text(p.label) })
                        }
                    }
                }
            }
            SectionCard(title = tr("Fin de tournée", "End of route")) {
                EndMode.entries.forEach { m ->
                    Row(Modifier.fillMaxWidth().selectable(selected = f.endMode == m, role = Role.RadioButton, onClick = { vm.update { it.copy(endMode = m) } }).padding(vertical = 4.dp), verticalAlignment = Alignment.CenterVertically) {
                        androidx.compose.material3.RadioButton(selected = f.endMode == m, onClick = null)
                        Text(m.label)
                    }
                }
                if (f.endMode == EndMode.CUSTOM_ADDRESS) {
                    AddressSearchField(tr("Adresse de fin", "End address"), onPick = { c ->
                        vm.update { it.copy(endLabel = c.label, endLat = c.lat, endLng = c.lng) }
                    }, initial = f.endLabel, key = "end")
                }
            }
            SectionCard(title = tr("Mode d'optimisation", "Optimisation mode")) {
                OptimizationMode.entries.forEach { m ->
                    Row(Modifier.fillMaxWidth().selectable(selected = f.mode == m, role = Role.RadioButton, onClick = { vm.update { it.copy(mode = m) } }).padding(vertical = 4.dp), verticalAlignment = Alignment.CenterVertically) {
                        androidx.compose.material3.RadioButton(selected = f.mode == m, onClick = null)
                        Column { Text(m.label); Text(m.description, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant) }
                    }
                }
            }
            SectionCard(title = tr("Pause du chauffeur", "Driver break")) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Text(tr("Planifier une pause", "Plan a break"), Modifier.weight(1f))
                    Switch(f.breakEnabled, { v -> vm.update { it.copy(breakEnabled = v) } })
                }
                if (f.breakEnabled) {
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        OutlinedButton(onClick = { timeTarget = "breakFrom" }, Modifier.weight(1f)) { Text(tr("Dès ", "From ") + TimeWindow.fmt(f.breakEarliest)) }
                        OutlinedButton(onClick = { timeTarget = "breakTo" }, Modifier.weight(1f)) { Text(tr("Au plus tard ", "By ") + TimeWindow.fmt(f.breakLatest)) }
                    }
                    LabeledField(f.breakDuration, { v -> vm.update { it.copy(breakDuration = v.filter(Char::isDigit).take(3)) } }, tr("Durée (min)", "Duration (min)"), keyboard = KeyboardType.Number)
                }
            }
            SectionCard(title = tr("Capacité du véhicule (facultatif)", "Vehicle capacity (optional)")) {
                LabeledField(f.capacity, { v -> vm.update { it.copy(capacity = v.filter(Char::isDigit).take(4)) } }, tr("Nombre maximal de colis", "Max parcels"), keyboard = KeyboardType.Number,
                    supporting = tr("Laissez vide pour ignorer la capacité.", "Leave empty to ignore capacity."))
            }
            if (f.isTemplate) SectionCard(title = tr("Récurrence du modèle", "Template recurrence")) {
                FlowRow(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                    dayNames.forEachIndexed { i, d ->
                        val day = i + 1
                        FilterChip(selected = day in f.recurrence, onClick = { vm.update { it.copy(recurrence = if (day in it.recurrence) it.recurrence - day else it.recurrence + day) } }, label = { Text(d) })
                    }
                }
            }
            Button(onClick = { vm.save { id -> nav.popBackStack(); nav.navigate(Routes.TourDetail(id)) } }, Modifier.fillMaxWidth().height(56.dp), shape = MaterialTheme.shapes.large) {
                Text(tr("Enregistrer", "Save"))
            }
        }
    }
    if (showDate) {
        val state = rememberDatePickerState(initialSelectedDateMillis = f.date.atStartOfDay().toInstant(ZoneOffset.UTC).toEpochMilli())
        DatePickerDialog(onDismissRequest = { showDate = false }, confirmButton = {
            TextButton(onClick = {
                state.selectedDateMillis?.let { ms -> vm.update { it.copy(date = Instant.ofEpochMilli(ms).atZone(ZoneOffset.UTC).toLocalDate()) } }
                showDate = false
            }) { Text("OK") }
        }) { DatePicker(state) }
    }
    timeTarget?.let { target ->
        val initial = when (target) { "start" -> f.startMin; "breakFrom" -> f.breakEarliest; else -> f.breakLatest }
        TimeDialog(initial, onDismiss = { timeTarget = null }) { min ->
            vm.update {
                when (target) { "start" -> it.copy(startMin = min); "breakFrom" -> it.copy(breakEarliest = min); else -> it.copy(breakLatest = min) }
            }
        }
    }
}

@Composable
fun TimeDialog(initialMin: Int, onDismiss: () -> Unit, onPick: (Int) -> Unit) {
    val state = rememberTimePickerState(initialHour = initialMin / 60, initialMinute = initialMin % 60, is24Hour = true)
    AlertDialog(
        onDismissRequest = onDismiss,
        confirmButton = { TextButton(onClick = { onPick(state.hour * 60 + state.minute); onDismiss() }) { Text("OK") } },
        dismissButton = { TextButton(onClick = onDismiss) { Text(tr("Annuler", "Cancel")) } },
        text = { TimePicker(state) },
    )
}

// ============================================================ Détail d'une tournée (liste des livraisons)

@HiltViewModel
class TourDetailViewModel @Inject constructor(
    savedState: SavedStateHandle,
    private val repo: TourRepository,
    private val geocoding: GeocodingService,
    private val exporter: FileExporter,
    private val settings: SettingsRepository,
    private val location: LocationProvider,
) : ViewModel() {
    private val tourId: String = savedState.get<String>("tourId")!!
    /** Dernier arrêt ajouté par la saisie rapide (pour « Annuler »). */
    val lastAdded = MutableStateFlow<Pair<String, Int>?>(null)

    /**
     * Saisie rapide : l'adresse choisie devient aussitôt un arrêt enregistré, sans formulaire.
     * Un commerce choisi dans Google Maps donne aussi le nom du client.
     */
    fun quickAdd(c: com.smktech.livareo.data.remote.GeocodeCandidate) = viewModelScope.launch {
        val place = c.placeId != null && c.type == "poi"
        val line = listOfNotNull(c.houseNumber, c.street).joinToString(" ").ifBlank { c.title ?: c.label }
        val stop = StopEntity(
            tourId = tourId, customerName = if (place) c.title else null, addressLine = line,
            houseNumber = c.houseNumber, street = c.street, postcode = c.postcode, city = c.city, lat = c.lat, lng = c.lng,
            geocodeQuality = if (c.type == "housenumber" || place) GeocodeQuality.VALIDATED else GeocodeQuality.APPROXIMATE,
            geocodeLabel = c.label, serviceMin = settings.current().defaultServiceMin,
        )
        val id = repo.saveStop(stop, "Ajout rapide")
        lastAdded.value = id to ((tour.value?.stops?.size ?: 0) + 1)
    }

    fun undoLastAdd() = viewModelScope.launch {
        lastAdded.value?.first?.let { repo.deleteStop(it) }
        lastAdded.value = null
    }

    /** Optimisation en un geste avec le mode de la tournée ; l'écran détaillé reste accessible. */
    fun optimize() = viewModelScope.launch {
        val t = tour.value ?: return@launch
        busy.value = true
        runCatching {
            val pos = if (location.hasPermission()) location.current() else null
            val p = kotlinx.coroutines.withContext(kotlinx.coroutines.Dispatchers.Default) { repo.prepareOptimization(tourId, t.tour.optimizationMode, pos) }
            repo.applyOptimization(p)
            p
        }.onSuccess { p ->
            val skipped = p.result.unassigned.size
            message.value = "Tournée optimisée" + (if (p.fromCurrentPosition) " depuis votre position" else "") + if (skipped > 0) " · $skipped arrêt(s) non planifié(s)" else ""
        }.onFailure { message.value = "Optimisation impossible : ${it.message}" }
        busy.value = false
    }

    /** Itinéraire restant dans Google Maps (circulation en temps réel). */
    fun trafficRoute(context: Context) {
        val rest = tour.value?.ordered?.filter { !it.status.isFinal }.orEmpty()
        if (!com.smktech.livareo.platform.NavigationLauncher.launchRoute(context, rest.map { it.navigationTarget to it.fullAddress }))
            message.value = "Aucun arrêt à afficher."
    }
    val tour: StateFlow<TourWithStops?> = repo.observeTour(tourId).stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), null)
    val message = MutableStateFlow<String?>(null)
    val busy = MutableStateFlow(false)

    fun move(stop: StopEntity, delta: Int) = viewModelScope.launch {
        val list = tour.value?.ordered?.toMutableList() ?: return@launch
        val i = list.indexOfFirst { it.id == stop.id }
        val j = (i + delta).coerceIn(0, list.lastIndex)
        if (i == j) return@launch
        list.add(j, list.removeAt(i))
        repo.reorder(tourId, list.map { it.id })
    }

    fun toggleLock(stop: StopEntity) = viewModelScope.launch { repo.toggleLock(stop.id) }
    fun setStatus(status: TourStatus) = viewModelScope.launch { repo.setStatus(tourId, status) }
    fun duplicate(template: Boolean, onDone: (String) -> Unit) = viewModelScope.launch { onDone(repo.duplicate(tourId, asTemplate = template)) }

    /** Valide les adresses saisies hors connexion : seules les correspondances sûres sont appliquées. */
    fun validatePending() = viewModelScope.launch {
        busy.value = true
        val pending = tour.value?.stops?.filter { it.geocodeQuality == GeocodeQuality.PENDING || it.geocodeQuality == GeocodeQuality.FAILED && it.lat == null }.orEmpty()
        var ok = 0; var review = 0
        for (s in pending) {
            val verdict = runCatching { geocoding.verify(s.fullAddress) }.getOrNull()
            if (verdict == null) { message.value = "Réseau indisponible : réessayez plus tard."; break }
            val c = verdict.confident
            if (c != null) {
                repo.saveStop(s.copy(lat = c.lat, lng = c.lng, geocodeQuality = GeocodeQuality.VALIDATED, geocodeLabel = c.label, postcode = s.postcode ?: c.postcode, city = s.city ?: c.city), "Adresse validée")
                ok++
            } else {
                repo.saveStop(s.copy(geocodeQuality = if (verdict.candidates.isEmpty()) GeocodeQuality.FAILED else GeocodeQuality.APPROXIMATE, geocodeLabel = verdict.message), "À vérifier")
                review++
            }
        }
        busy.value = false
        if (pending.isEmpty()) message.value = "Aucune adresse en attente."
        else if (message.value == null) message.value = "$ok adresse(s) validée(s), $review à vérifier manuellement."
    }

    fun export(context: Context, kind: String) = viewModelScope.launch {
        val t = tour.value ?: return@launch
        val intent = when (kind) {
            "csv" -> exporter.shareIntent(exporter.csv(t), "text/csv")
            "xlsx" -> exporter.shareIntent(exporter.xlsx(t), "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
            "pdf" -> exporter.shareIntent(exporter.pdf(t), "application/pdf")
            else -> exporter.shareText(exporter.text(t))
        }
        context.startActivity(intent)
    }
}

/** Écran 5 : liste des livraisons d'une tournée. */
@Composable
fun TourDetailScreen(tourId: String, nav: NavHostController, vm: TourDetailViewModel = hiltViewModel()) {
    val tw by vm.tour.collectAsStateWithLifecycle()
    val message by vm.message.collectAsStateWithLifecycle()
    val busy by vm.busy.collectAsStateWithLifecycle()
    val context = LocalContext.current
    var reorder by rememberSaveable { mutableStateOf(false) }
    var addSheet by remember { mutableStateOf(false) }
    var shareMenu by remember { mutableStateOf(false) }
    var moreMenu by remember { mutableStateOf(false) }
    LaunchedEffect(message) { message?.let { Toast.makeText(context, it, Toast.LENGTH_LONG).show(); vm.message.value = null } }
    val t = tw
    Scaffold(
        topBar = {
            LivareoTopBar(t?.tour?.name ?: "", onBack = { nav.popBackStack() }) {
                IconButton(onClick = { nav.navigate(Routes.TourEdit(tourId)) }) { Icon(Icons.Filled.Edit, tr("Modifier", "Edit")) }
                Column {
                    IconButton(onClick = { shareMenu = true }) { Icon(Icons.Filled.Share, tr("Exporter", "Export")) }
                    DropdownMenu(shareMenu, { shareMenu = false }) {
                        listOf("pdf" to "PDF", "xlsx" to "Excel (XLSX)", "csv" to "CSV", "text" to tr("Texte", "Text")).forEach { (k, l) ->
                            DropdownMenuItem(text = { Text(l) }, onClick = { shareMenu = false; vm.export(context, k) })
                        }
                    }
                }
                Column {
                    IconButton(onClick = { moreMenu = true }) { Icon(Icons.Filled.MoreVert, tr("Plus", "More")) }
                    DropdownMenu(moreMenu, { moreMenu = false }) {
                        DropdownMenuItem(text = { Text(tr("Autres modes d'ajout…", "More ways to add…")) }, onClick = { moreMenu = false; addSheet = true })
                        DropdownMenuItem(text = { Text(tr("Dupliquer", "Duplicate")) }, onClick = { moreMenu = false; vm.duplicate(false) { nav.navigate(Routes.TourDetail(it)) } })
                        DropdownMenuItem(text = { Text(tr("Enregistrer comme modèle", "Save as template")) }, onClick = { moreMenu = false; vm.duplicate(true) { vm.message.value = "Modèle créé." } })
                        DropdownMenuItem(text = { Text(tr("Valider les adresses en attente", "Validate pending addresses")) }, onClick = { moreMenu = false; vm.validatePending() })
                        DropdownMenuItem(text = { Text(tr("Vérifier le chargement (codes-barres)", "Check loading (barcodes)")) }, onClick = { moreMenu = false; nav.navigate(Routes.Barcode(tourId, "LOAD")) })
                    }
                }
            }
        },
    ) { pad ->
        if (t == null) {
            Column(Modifier.padding(pad).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) { repeat(4) { com.smktech.livareo.ui.components.SkeletonBlock(70.dp) } }
            return@Scaffold
        }
        val duplicates = remember(t.stops) {
            DuplicateDetector.detect(t.stops.map { DuplicateCandidate(it.id, it.customerName, it.fullAddress, it.parcelRef) })
        }
        val dupKind = remember(duplicates) { duplicates.flatMap { g -> g.ids.map { it to g.kind } }.toMap() }
        val ordered = t.ordered
        val lastAdded by vm.lastAdded.collectAsStateWithLifecycle()
        Column(Modifier.padding(pad).fillMaxSize()) {
            // Plan du circuit : points numérotés et colorés, tracé, recadrage à chaque ajout.
            TourMapPreview(t, onOpen = { nav.navigate(Routes.TourMap(tourId)) }, Modifier.fillMaxWidth().height(230.dp))
        LazyColumn(Modifier.weight(1f), contentPadding = PaddingValues(16.dp, 12.dp, 16.dp, 100.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
            item {
                // Saisie rapide : chaque adresse choisie est enregistrée aussitôt, le champ se vide pour la suivante.
                Row(verticalAlignment = Alignment.Top) {
                    AddressSearchField(
                        tr("Ajouter un arrêt", "Add a stop"), onPick = vm::quickAdd,
                        modifier = Modifier.weight(1f), key = "quick-$tourId",
                        near = ordered.lastOrNull { it.position != null }?.position ?: t.tour.start,
                    )
                    IconButton(onClick = { nav.navigate(Routes.Ocr(tourId)) }, Modifier.padding(top = 4.dp)) { Icon(Icons.Filled.DocumentScanner, tr("Scanner une feuille", "Scan a sheet")) }
                    IconButton(onClick = { nav.navigate(Routes.Voice(tourId)) }, Modifier.padding(top = 4.dp)) { Icon(Icons.Filled.Mic, tr("Dicter", "Dictate")) }
                }
            }
            lastAdded?.let { (_, n) ->
                item {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Icon(Icons.Filled.CheckCircle, null, tint = LocalStatusColors.current.success, modifier = Modifier.size(18.dp))
                        Text(tr(" Arrêt $n enregistré", " Stop $n saved"), style = MaterialTheme.typography.bodyMedium, modifier = Modifier.weight(1f))
                        TextButton(onClick = vm::undoLastAdd) { Text(tr("Annuler", "Undo")) }
                    }
                }
            }
            item {
                SectionCard {
                    Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                        com.smktech.livareo.ui.components.Metric(tr("Arrêts", "Stops"), t.total.toString(), Modifier.weight(1f))
                        com.smktech.livareo.ui.components.Metric(tr("Distance", "Distance"), formatKm(t.tour.plannedDistanceM), Modifier.weight(1.3f), hint = if (t.tour.approximate) tr("Approximative", "Approx.") else null)
                        com.smktech.livareo.ui.components.Metric(tr("Conduite", "Driving"), formatDuration(t.tour.plannedDrivingSec), Modifier.weight(1.3f))
                        com.smktech.livareo.ui.components.Metric(tr("Fin", "End"), t.tour.plannedEndEpoch?.toLocalTimeText() ?: "—", Modifier.weight(1f))
                    }
                }
            }
            if (!t.tour.isTemplate) item {
                Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                    // Optimiser en un geste ; « Démarrer » ouvre le mode livreur (Waze / Maps, Livré en un geste).
                    OutlinedButton(onClick = vm::optimize, enabled = !busy && ordered.count { !it.status.isFinal } >= 2, modifier = Modifier.weight(1f).heightIn(min = 54.dp)) {
                        Icon(Icons.Filled.AutoAwesome, null); Spacer(Modifier.width(6.dp)); Text(if (t.tour.lastOptimizedAt != null) tr("Réoptimiser", "Re-optimise") else tr("Optimiser", "Optimise"))
                    }
                    Button(onClick = { nav.navigate(Routes.Driver(tourId)) }, enabled = t.remaining > 0, modifier = Modifier.weight(1f).heightIn(min = 54.dp)) {
                        Icon(Icons.Filled.PlayArrow, null); Spacer(Modifier.width(6.dp))
                        Text(when (t.tour.status) { TourStatus.IN_PROGRESS -> tr("Continuer", "Continue"); TourStatus.PAUSED -> tr("Reprendre", "Resume"); else -> tr("Démarrer", "Start") })
                    }
                }
            }
            item {
                Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                    com.smktech.livareo.ui.components.QuickAction(Icons.Filled.Traffic, tr("Trafic", "Traffic"), { vm.trafficRoute(context) }, Modifier.weight(1f), enabled = t.remaining > 0)
                    com.smktech.livareo.ui.components.QuickAction(Icons.Filled.Tune, tr("Options", "Options"), { nav.navigate(Routes.Optimize(tourId)) }, Modifier.weight(1f), enabled = !t.tour.isTemplate && ordered.any { !it.status.isFinal })
                    com.smktech.livareo.ui.components.QuickAction(Icons.Filled.Inventory2, tr("Chargement", "Loading"), { nav.navigate(Routes.Loading(tourId)) }, Modifier.weight(1f))
                    com.smktech.livareo.ui.components.QuickAction(Icons.Filled.SwapVert, if (reorder) tr("Terminer", "Done") else tr("Réorganiser", "Reorder"), { reorder = !reorder }, Modifier.weight(1f))
                }
            }
            if (t.tour.status == TourStatus.IN_PROGRESS) item {
                TextButton(onClick = { vm.setStatus(TourStatus.PAUSED) }) { Icon(Icons.Filled.Pause, null); Text(tr(" Mettre la tournée en pause", " Pause route")) }
            }
            if (busy) item { LinearProgressIndicator(Modifier.fillMaxWidth()) }
            t.tour.optimizationProvider?.let { p ->
                item { Text(tr("Calculé par ", "Computed by ") + p, style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant) }
            }
            if (t.tour.approximate) item { InfoBanner(tr("Ordre calculé à vol d'oiseau (aucune donnée routière disponible) : distances et horaires approximatifs.", "Order computed as the crow flies: approximate distances and times."), kind = BannerKind.WARNING) }
            val pendingCount = t.stops.count { it.geocodeQuality == GeocodeQuality.PENDING }
            if (pendingCount > 0) item { InfoBanner(tr("$pendingCount adresse(s) à valider. Menu ⋮ > Valider les adresses en attente.", "$pendingCount address(es) to validate."), kind = BannerKind.WARNING) }
            if (ordered.isEmpty()) item {
                EmptyState(Icons.Filled.EditLocationAlt, tr("Aucun arrêt", "No stops"), tr("Tapez une adresse ou le nom d'un commerce ci-dessus : elle est ajoutée aussitôt. Vous pouvez aussi scanner une feuille ou dicter.", "Type an address or business name above: it's added at once. You can also scan a sheet or dictate."))
            }
            items(ordered, key = { it.id }) { s ->
                StopRow(ordered.indexOf(s) + 1, s, dupKind[s.id], reorder,
                    onClick = { nav.navigate(Routes.StopDetail(s.id)) },
                    onUp = { vm.move(s, -1) }, onDown = { vm.move(s, 1) }, onLock = { vm.toggleLock(s) })
            }
        }
        }
    }
    if (addSheet) {
        ModalBottomSheet(onDismissRequest = { addSheet = false }) {
            Column(Modifier.padding(16.dp, 0.dp, 16.dp, 32.dp)) {
                Text(tr("Ajouter des livraisons", "Add deliveries"), style = MaterialTheme.typography.titleLarge)
                Spacer(Modifier.height(8.dp))
                listOf(
                    Triple(Icons.Filled.Edit, tr("Saisie détaillée (créneau, code, instructions…)", "Detailed entry")) { nav.navigate(Routes.StopEdit(tourId)) },
                    Triple(Icons.Filled.Mic, tr("Dictée vocale", "Voice")) { nav.navigate(Routes.Voice(tourId)) },
                    Triple(Icons.Filled.DocumentScanner, tr("Photo d'étiquette ou de liste (OCR)", "Label or list photo (OCR)")) { nav.navigate(Routes.Ocr(tourId)) },
                    Triple(Icons.Filled.QrCodeScanner, tr("Code-barres d'un colis", "Parcel barcode")) { nav.navigate(Routes.Barcode(tourId, "FIND")) },
                    Triple(Icons.Filled.UploadFile, tr("Importer un fichier (CSV, Excel, PDF, texte)", "Import a file")) { nav.navigate(Routes.Import(tourId)) },
                ).forEach { (icon, label, action) ->
                    com.smktech.livareo.ui.components.SettingRow(label, icon = icon, onClick = { addSheet = false; action() })
                }
            }
        }
    }
}

@Composable
fun StopRow(number: Int, s: StopEntity, dup: DuplicateKind?, reorder: Boolean, onClick: () -> Unit, onUp: () -> Unit, onDown: () -> Unit, onLock: () -> Unit) {
    val status = LocalStatusColors.current
    SectionCard(onClick = onClick) {
        Row(verticalAlignment = Alignment.Top) {
            StopNumber(number, if (s.status.isFinal) statusColor(s.status) else when (s.priority) {
                Priority.URGENT -> status.danger; Priority.HIGH -> status.warning; else -> MaterialTheme.colorScheme.primary
            })
            Spacer(Modifier.width(12.dp))
            Column(Modifier.weight(1f)) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Text(s.title, style = MaterialTheme.typography.titleSmall, maxLines = 1, overflow = TextOverflow.Ellipsis, modifier = Modifier.weight(1f, fill = false))
                    if (s.locked) Icon(Icons.Filled.Lock, tr("Verrouillé", "Locked"), Modifier.padding(start = 4.dp).size(16.dp), tint = MaterialTheme.colorScheme.primary)
                }
                if (s.customerName != null) Text(s.fullAddress, style = MaterialTheme.typography.bodySmall, maxLines = 2, color = MaterialTheme.colorScheme.onSurfaceVariant)
                val info = listOfNotNull(
                    s.window.describe().ifBlank { null },
                    if (s.priority != Priority.NORMAL) s.priority.label else null,
                    if (s.sequenceConstraint != com.smktech.livareo.domain.model.SequenceConstraint.NONE) s.sequenceConstraint.label else null,
                    "${s.parcelCount} colis",
                    s.etaEpoch?.let { "ETA " + it.toLocalTimeText() },
                ).joinToString(" · ")
                Text(info, style = MaterialTheme.typography.labelMedium, color = MaterialTheme.colorScheme.onSurfaceVariant)
                if (s.geocodeQuality != GeocodeQuality.VALIDATED && s.geocodeQuality != GeocodeQuality.MANUAL_PIN) {
                    Text("⚠ " + s.geocodeQuality.label, style = MaterialTheme.typography.labelMedium, color = status.warning)
                }
                s.unassignedReason?.let { Text("⚠ " + tr("Non planifié : ", "Not planned: ") + it, style = MaterialTheme.typography.labelMedium, color = status.danger) }
                dup?.let { Text("⧉ " + it.label, style = MaterialTheme.typography.labelMedium, color = if (it == DuplicateKind.SAME_ADDRESS) MaterialTheme.colorScheme.primary else status.warning) }
            }
            if (reorder) {
                Column {
                    IconButton(onClick = onUp, enabled = !s.status.isFinal) { Icon(Icons.Filled.ArrowUpward, tr("Monter", "Move up")) }
                    IconButton(onClick = onLock) { Icon(Icons.Filled.Lock, if (s.locked) tr("Déverrouiller", "Unlock") else tr("Verrouiller", "Lock"), tint = if (s.locked) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.outline) }
                    IconButton(onClick = onDown, enabled = !s.status.isFinal) { Icon(Icons.Filled.ArrowDownward, tr("Descendre", "Move down")) }
                }
            } else StatusChip(s.status)
        }
    }
}

/** Demande une permission au moment où elle est utile ; renvoie la fonction de déclenchement. */
@Composable
fun rememberPermissionLauncher(permission: String, onResult: (Boolean) -> Unit): () -> Unit {
    val context = LocalContext.current
    val launcher = androidx.activity.compose.rememberLauncherForActivityResult(androidx.activity.result.contract.ActivityResultContracts.RequestPermission(), onResult)
    return {
        if (androidx.core.content.ContextCompat.checkSelfPermission(context, permission) == android.content.pm.PackageManager.PERMISSION_GRANTED) onResult(true)
        else launcher.launch(permission)
    }
}

@Suppress("unused")
private val unusedIcons = listOf(Icons.Filled.Warning, Icons.Filled.FactCheck)
