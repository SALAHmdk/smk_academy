package com.smktech.livareo.ui.screens

import android.graphics.Bitmap
import android.graphics.Canvas as AndroidCanvas
import android.graphics.Paint as AndroidPaint
import android.graphics.Path as AndroidPath
import android.net.Uri
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.gestures.detectDragGestures
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Call
import androidx.compose.material.icons.filled.CameraAlt
import androidx.compose.material.icons.filled.CheckCircle
import androidx.compose.material.icons.filled.Delete
import androidx.compose.material.icons.filled.Draw
import androidx.compose.material.icons.filled.Edit
import androidx.compose.material.icons.filled.Map
import androidx.compose.material.icons.filled.Mic
import androidx.compose.material.icons.filled.Navigation
import androidx.compose.material.icons.filled.QrCodeScanner
import androidx.compose.material.icons.filled.Replay
import com.smktech.livareo.ui.components.Button
import androidx.compose.material3.DropdownMenu
import androidx.compose.material3.DropdownMenuItem
import com.smktech.livareo.ui.components.FilterChip
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import com.smktech.livareo.ui.components.OutlinedButton
import androidx.compose.material3.Scaffold
import com.smktech.livareo.ui.components.Switch
import androidx.compose.material3.Text
import com.smktech.livareo.ui.components.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.StrokeJoin
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.lifecycle.SavedStateHandle
import androidx.lifecycle.ViewModel
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewModelScope
import androidx.navigation.NavHostController
import coil3.compose.AsyncImage
import com.smktech.livareo.data.db.ProofEntity
import com.smktech.livareo.data.db.StopEntity
import com.smktech.livareo.data.db.toLocalTimeText
import com.smktech.livareo.data.files.ProofStorage
import com.smktech.livareo.data.remote.GeocodeCandidate
import com.smktech.livareo.data.remote.GeocodingService
import com.smktech.livareo.data.repo.SettingsRepository
import com.smktech.livareo.data.repo.TourRepository
import com.smktech.livareo.domain.model.GeocodeQuality
import com.smktech.livareo.domain.model.Priority
import com.smktech.livareo.domain.model.SequenceConstraint
import com.smktech.livareo.domain.model.StopStatus
import com.smktech.livareo.domain.model.StopType
import com.smktech.livareo.domain.model.TimeWindow
import com.smktech.livareo.domain.model.TimeWindowKind
import com.smktech.livareo.domain.model.VehicleZone
import com.smktech.livareo.domain.parsing.StopDraft
import com.smktech.livareo.platform.LocationProvider
import com.smktech.livareo.platform.NavApp
import com.smktech.livareo.platform.NavigationLauncher
import com.smktech.livareo.platform.Speaker
import com.smktech.livareo.ui.components.BannerKind
import com.smktech.livareo.ui.components.ConfirmDialog
import com.smktech.livareo.ui.components.InfoBanner
import com.smktech.livareo.ui.components.LabeledField
import com.smktech.livareo.ui.components.LivareoTopBar
import com.smktech.livareo.ui.components.SectionCard
import com.smktech.livareo.ui.components.StatusChip
import com.smktech.livareo.ui.components.tr
import com.smktech.livareo.ui.navigation.Routes
import com.smktech.livareo.ui.theme.LocalStatusColors
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch
import java.io.File
import javax.inject.Inject

/** Convertit un brouillon (voix, OCR, import) en arrêt, avec ou sans candidat géocodé confirmé. */
fun StopDraft.toStop(tourId: String, candidate: GeocodeCandidate?, serviceMin: Int, quality: GeocodeQuality? = null): StopEntity {
    val number = houseNumber ?: candidate?.houseNumber
    val streetName = street ?: candidate?.street
    val line = listOfNotNull(number, streetName).joinToString(" ").ifBlank { addressQuery.ifBlank { candidate?.label ?: "Adresse à compléter" } }
    return StopEntity(
        tourId = tourId, customerName = customerName, addressLine = line, houseNumber = number, street = streetName,
        postcode = postcode ?: candidate?.postcode, city = city ?: candidate?.city,
        lat = candidate?.lat, lng = candidate?.lng,
        geocodeQuality = quality ?: if (candidate != null) GeocodeQuality.VALIDATED else GeocodeQuality.PENDING,
        geocodeLabel = candidate?.label, phone = phone, accessCode = accessCode, building = building, floor = floor,
        apartment = apartment, instructions = instructions, parcelRef = parcelRef, parcelCount = parcelCount ?: 1,
        serviceMin = serviceMin, windowKind = windowKind, windowStartMin = windowStartMin, windowEndMin = windowEndMin,
        windowHard = windowHard, priority = priority, sequenceConstraint = sequence,
    )
}

// ============================================================ Écran 6 : ajout / modification manuelle

@HiltViewModel
class StopEditViewModel @Inject constructor(
    private val repo: TourRepository,
    private val settings: SettingsRepository,
    private val geocoding: GeocodingService,
    private val location: LocationProvider,
) : ViewModel() {
    val stop = MutableStateFlow<StopEntity?>(null)
    val error = MutableStateFlow<String?>(null)
    val verdictMessage = MutableStateFlow<String?>(null)
    val suggestions = MutableStateFlow<List<GeocodeCandidate>>(emptyList())
    /** Enlèvements de la tournée, pour lier une livraison au colis enlevé (précédence respectée par l'optimisation). */
    val pickups = MutableStateFlow<List<StopEntity>>(emptyList())
    private var loaded = false

    fun load(tourId: String, stopId: String?) {
        if (loaded) return
        loaded = true
        viewModelScope.launch {
            stop.value = stopId?.let { repo.getStop(it) } ?: StopEntity(tourId = tourId, addressLine = "", serviceMin = settings.current().defaultServiceMin)
            pickups.value = repo.getTour(tourId)?.ordered.orEmpty().filter { it.type == StopType.PICKUP && it.id != stopId }
        }
    }

    fun update(f: (StopEntity) -> StopEntity) { stop.value = stop.value?.let(f) }

    fun pick(c: GeocodeCandidate) = update {
        it.copy(
            // Un commerce choisi dans Google Maps renseigne le nom du client s'il est vide.
            customerName = it.customerName ?: c.title?.takeIf { _ -> c.placeId != null && c.type == "poi" },
            addressLine = listOfNotNull(c.houseNumber, c.street).joinToString(" ").ifBlank { c.label },
            houseNumber = c.houseNumber, street = c.street, postcode = c.postcode, city = c.city, lat = c.lat, lng = c.lng,
            geocodeQuality = if (c.type == "housenumber" || (c.placeId != null && c.type == "poi")) GeocodeQuality.VALIDATED else GeocodeQuality.APPROXIMATE, geocodeLabel = c.label,
        )
    }.also { suggestions.value = emptyList(); verdictMessage.value = if (c.type != "housenumber" && !(c.placeId != null && c.type == "poi")) "Numéro non vérifié : placez le point précis si nécessaire." else null }

    /** Point placé à la main : position validée par le livreur (« point placé manuellement »). */
    fun placeManually(lat: Double, lng: Double) = update { it.copy(lat = lat, lng = lng, geocodeQuality = GeocodeQuality.MANUAL_PIN) }

    fun pinHere() = viewModelScope.launch {
        val p = location.current() ?: run { error.value = "Position indisponible."; return@launch }
        update { it.copy(lat = p.lat, lng = p.lng, geocodeQuality = GeocodeQuality.MANUAL_PIN) }
        runCatching { geocoding.reverse(p) }.getOrNull()?.let { c -> if (stop.value?.addressLine.isNullOrBlank()) pick(c).also { update { s -> s.copy(geocodeQuality = GeocodeQuality.MANUAL_PIN) } } }
    }

    fun save(onDone: () -> Unit) = viewModelScope.launch {
        val s = stop.value ?: return@launch
        if (s.addressLine.isBlank()) { error.value = "Saisissez une adresse."; return@launch }
        if (s.windowKind == TimeWindowKind.BETWEEN && (s.windowStartMin ?: 0) > (s.windowEndMin ?: 0)) { error.value = "Le début du créneau doit précéder sa fin."; return@launch }
        // Adresse tapée sans choisir de suggestion : vérification, jamais de correction silencieuse.
        if (s.lat == null) {
            val verdict = runCatching { geocoding.verify(s.fullAddress) }.getOrNull()
            when {
                verdict == null -> { repo.saveStop(s.copy(geocodeQuality = GeocodeQuality.PENDING)); onDone(); return@launch }
                verdict.confident != null -> { pick(verdict.confident); repo.saveStop(stop.value!!); onDone(); return@launch }
                else -> { suggestions.value = verdict.candidates; verdictMessage.value = verdict.message; return@launch }
            }
        }
        repo.saveStop(s)
        onDone()
    }

    fun saveAnyway(onDone: () -> Unit) = viewModelScope.launch {
        stop.value?.let { repo.saveStop(it.copy(geocodeQuality = GeocodeQuality.FAILED)) }
        onDone()
    }
}

@Composable
fun StopEditScreen(tourId: String, stopId: String?, nav: NavHostController, vm: StopEditViewModel = hiltViewModel()) {
    LaunchedEffect(Unit) { vm.load(tourId, stopId) }
    val s by vm.stop.collectAsStateWithLifecycle()
    val error by vm.error.collectAsStateWithLifecycle()
    val verdict by vm.verdictMessage.collectAsStateWithLifecycle()
    val suggestions by vm.suggestions.collectAsStateWithLifecycle()
    var timeTarget by remember { mutableStateOf<String?>(null) }
    val locPerm = rememberPermissionLauncher(android.Manifest.permission.ACCESS_FINE_LOCATION) { if (it) vm.pinHere() }
    // Résultats du placement manuel sur la carte.
    val handle = remember { nav.currentBackStackEntry?.savedStateHandle } // entrée de CET écran, figée à la première composition
    val pickedPos by (handle?.getStateFlow<String?>("picked_POSITION", null) ?: kotlinx.coroutines.flow.MutableStateFlow(null)).collectAsStateWithLifecycle()
    val pickedAccess by (handle?.getStateFlow<String?>("picked_ACCESS", null) ?: kotlinx.coroutines.flow.MutableStateFlow(null)).collectAsStateWithLifecycle()
    LaunchedEffect(pickedPos) { pickedPos?.split(",")?.mapNotNull { it.toDoubleOrNull() }?.takeIf { it.size == 2 }?.let { (la, ln) -> vm.placeManually(la, ln); handle?.set("picked_POSITION", null) } }
    LaunchedEffect(pickedAccess) { pickedAccess?.split(",")?.mapNotNull { it.toDoubleOrNull() }?.takeIf { it.size == 2 }?.let { (la, ln) -> vm.update { it.copy(accessLat = la, accessLng = ln) }; handle?.set("picked_ACCESS", null) } }
    val st = s ?: return
    Scaffold(topBar = {
        LivareoTopBar(if (stopId == null) tr("Nouvelle livraison", "New delivery") else tr("Modifier la livraison", "Edit delivery"), onBack = { nav.popBackStack() }) {
            IconButton(onClick = { nav.navigate(Routes.Voice(tourId)) }) { Icon(Icons.Filled.Mic, tr("Dicter", "Dictate")) }
        }
    }) { pad ->
        Column(Modifier.padding(pad).verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            error?.let { InfoBanner(it, kind = BannerKind.ERROR) }
            FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                StopType.entries.forEach { t -> FilterChip(st.type == t, { vm.update { it.copy(type = t) } }, label = { Text(t.label) }) }
            }
            val pickups by vm.pickups.collectAsStateWithLifecycle()
            if (st.type != StopType.PICKUP && pickups.isNotEmpty()) {
                Text(tr("Colis enlevé à (livré après l'enlèvement)", "Parcel picked up at (delivered after pickup)"), style = MaterialTheme.typography.labelLarge)
                FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    FilterChip(st.pairedStopId == null, { vm.update { it.copy(pairedStopId = null) } }, label = { Text(tr("Aucun", "None")) })
                    pickups.forEach { p -> FilterChip(st.pairedStopId == p.id, { vm.update { it.copy(pairedStopId = p.id) } }, label = { Text(p.title, maxLines = 1) }) }
                }
            }
            LabeledField(st.customerName.orEmpty(), { v -> vm.update { it.copy(customerName = v.ifBlank { null }) } }, tr("Nom du client", "Customer name"))
            AddressSearchField(tr("Adresse ou nom du lieu", "Address or place name"), onPick = vm::pick, initial = st.geocodeLabel ?: st.addressLine, key = "stop",
                near = st.position, onTextChange = { v -> vm.update { it.copy(addressLine = v, lat = null, lng = null, geocodeQuality = GeocodeQuality.PENDING, postcode = null, city = null) } })
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp), verticalAlignment = Alignment.CenterVertically) {
                Text(st.geocodeQuality.label, style = MaterialTheme.typography.labelMedium,
                    color = if (st.geocodeQuality == GeocodeQuality.VALIDATED || st.geocodeQuality == GeocodeQuality.MANUAL_PIN) LocalStatusColors.current.success else LocalStatusColors.current.warning,
                    modifier = Modifier.weight(1f))
                TextButton(onClick = { locPerm() }) { Text(tr("Ma position actuelle", "Use my position")) }
            }
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                OutlinedButton(onClick = { nav.navigate(Routes.PickPoint(st.lat, st.lng, "POSITION")) }, Modifier.weight(1f)) { Text(tr("Placer sur la carte", "Place on map")) }
                OutlinedButton(onClick = { nav.navigate(Routes.PickPoint(st.accessLat ?: st.lat, st.accessLng ?: st.lng, "ACCESS")) }, Modifier.weight(1f)) {
                    Text(if (st.accessLat != null) tr("Accès défini ✓", "Access set ✓") else tr("Point d'accès", "Access point"))
                }
            }
            if (st.accessLat != null) TextButton(onClick = { vm.update { it.copy(accessLat = null, accessLng = null) } }) { Text(tr("Retirer le point d'accès", "Remove access point")) }
            verdict?.let { InfoBanner(it, kind = BannerKind.WARNING) }
            if (suggestions.isNotEmpty()) SectionCard(title = tr("Confirmez l'adresse", "Confirm the address")) {
                suggestions.forEach { c ->
                    TextButton(onClick = { vm.pick(c) }) { Text(c.label + " (" + (c.score * 100).toInt() + " %)") }
                }
                TextButton(onClick = { vm.saveAnyway { nav.popBackStack() } }) { Text(tr("Enregistrer sans position (à corriger plus tard)", "Save without position")) }
            }
            SectionCard(title = tr("Accès", "Access")) {
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    LabeledField(st.building.orEmpty(), { v -> vm.update { it.copy(building = v.ifBlank { null }) } }, tr("Bâtiment", "Building"), Modifier.weight(1f))
                    LabeledField(st.floor.orEmpty(), { v -> vm.update { it.copy(floor = v.ifBlank { null }) } }, tr("Étage", "Floor"), Modifier.weight(1f))
                    LabeledField(st.apartment.orEmpty(), { v -> vm.update { it.copy(apartment = v.ifBlank { null }) } }, tr("Appt", "Apt"), Modifier.weight(1f))
                }
                Spacer(Modifier.height(8.dp))
                LabeledField(st.accessCode.orEmpty(), { v -> vm.update { it.copy(accessCode = v.ifBlank { null }) } }, tr("Code d'accès", "Access code"),
                    supporting = tr("Jamais lu à voix haute.", "Never read aloud."))
                LabeledField(st.phone.orEmpty(), { v -> vm.update { it.copy(phone = v.ifBlank { null }) } }, tr("Téléphone (facultatif)", "Phone (optional)"), keyboard = KeyboardType.Phone)
                LabeledField(st.instructions.orEmpty(), { v -> vm.update { it.copy(instructions = v.ifBlank { null }) } }, tr("Instructions de livraison", "Delivery instructions"), singleLine = false)
            }
            SectionCard(title = tr("Colis", "Parcels")) {
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    LabeledField(st.parcelCount.toString(), { v -> vm.update { it.copy(parcelCount = v.filter(Char::isDigit).take(3).toIntOrNull() ?: 1) } }, tr("Nombre", "Count"), Modifier.weight(1f), keyboard = KeyboardType.Number)
                    LabeledField(st.parcelRef.orEmpty(), { v -> vm.update { it.copy(parcelRef = v.ifBlank { null }) } }, tr("Référence", "Reference"), Modifier.weight(2f))
                }
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    LabeledField(st.weightKg?.toString().orEmpty(), { v -> vm.update { it.copy(weightKg = v.replace(',', '.').toDoubleOrNull()) } }, tr("Poids (kg)", "Weight (kg)"), Modifier.weight(1f), keyboard = KeyboardType.Decimal)
                    LabeledField(st.volumeL?.toString().orEmpty(), { v -> vm.update { it.copy(volumeL = v.replace(',', '.').toDoubleOrNull()) } }, tr("Volume (L)", "Volume (L)"), Modifier.weight(1f), keyboard = KeyboardType.Decimal)
                    LabeledField(st.serviceMin.toString(), { v -> vm.update { it.copy(serviceMin = v.filter(Char::isDigit).take(3).toIntOrNull() ?: 3) } }, tr("Sur place (min)", "On site (min)"), Modifier.weight(1f), keyboard = KeyboardType.Number)
                }
                Text(tr("Emplacement dans le véhicule", "Location in vehicle"), style = MaterialTheme.typography.labelLarge)
                FlowRow(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                    VehicleZone.entries.forEach { z -> FilterChip(st.vehicleZone == z, { vm.update { it.copy(vehicleZone = z) } }, label = { Text(z.label) }) }
                }
                LabeledField(st.zoneDetail.orEmpty(), { v -> vm.update { it.copy(zoneDetail = v.ifBlank { null }) } }, tr("Précision (ex. bac 3)", "Detail (e.g. bin 3)"))
            }
            SectionCard(title = tr("Créneau et priorité", "Time window and priority")) {
                FlowRow(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                    TimeWindowKind.entries.forEach { k -> FilterChip(st.windowKind == k, { vm.update { it.copy(windowKind = k) } }, label = { Text(k.label) }) }
                }
                if (st.windowKind != TimeWindowKind.NONE) {
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        if (st.windowKind != TimeWindowKind.BEFORE) OutlinedButton(onClick = { timeTarget = "start" }, Modifier.weight(1f)) {
                            Text((if (st.windowKind == TimeWindowKind.APPOINTMENT) tr("À ", "At ") else tr("Après ", "After ")) + TimeWindow.fmt(st.windowStartMin))
                        }
                        if (st.windowKind == TimeWindowKind.BEFORE || st.windowKind == TimeWindowKind.BETWEEN) OutlinedButton(onClick = { timeTarget = "end" }, Modifier.weight(1f)) {
                            Text(tr("Avant ", "Before ") + TimeWindow.fmt(st.windowEndMin))
                        }
                    }
                    if (st.windowKind != TimeWindowKind.APPOINTMENT) Row(verticalAlignment = Alignment.CenterVertically) {
                        Column(Modifier.weight(1f)) {
                            Text(if (st.windowHard) tr("Contrainte obligatoire", "Mandatory") else tr("Préférence flexible", "Flexible preference"))
                            Text(tr("Une préférence peut être dépassée si nécessaire.", "A preference may be missed if needed."), style = MaterialTheme.typography.bodySmall)
                        }
                        Switch(st.windowHard, { v -> vm.update { it.copy(windowHard = v) } })
                    }
                }
                HorizontalDivider(Modifier.padding(vertical = 8.dp))
                FlowRow(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                    Priority.entries.forEach { p -> FilterChip(st.priority == p, { vm.update { it.copy(priority = p) } }, label = { Text(p.label) }) }
                }
                FlowRow(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                    SequenceConstraint.entries.forEach { q -> FilterChip(st.sequenceConstraint == q, { vm.update { it.copy(sequenceConstraint = q) } }, label = { Text(q.label) }) }
                }
            }
            LabeledField(st.notes.orEmpty(), { v -> vm.update { it.copy(notes = v.ifBlank { null }) } }, tr("Notes", "Notes"), singleLine = false)
            Button(onClick = { vm.save { nav.popBackStack() } }, Modifier.fillMaxWidth().height(56.dp), shape = MaterialTheme.shapes.large) { Text(tr("Enregistrer", "Save")) }
        }
    }
    timeTarget?.let { target ->
        TimeDialog((if (target == "start") st.windowStartMin else st.windowEndMin) ?: 10 * 60, { timeTarget = null }) { m ->
            vm.update { if (target == "start") it.copy(windowStartMin = m) else it.copy(windowEndMin = m) }
        }
    }
}

// ============================================================ Écran 14 : détail de livraison

@HiltViewModel
class StopDetailViewModel @Inject constructor(
    savedState: SavedStateHandle,
    private val repo: TourRepository,
    private val speaker: Speaker,
) : ViewModel() {
    private val stopId: String = savedState.get<String>("stopId")!!
    val stop = repo.observeStop(stopId).stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), null)
    val events = repo.observeEvents(stopId).stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())
    val proofs = repo.observeProofs(stopId).stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())
    val parcels = repo.observeStopParcels(stopId).stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())

    fun setStatus(status: StopStatus, reason: String? = null) = viewModelScope.launch { repo.updateStopStatus(stopId, status, reason) }
    fun retry() = viewModelScope.launch { repo.retryStop(stopId) }
    fun delete(onDone: () -> Unit) = viewModelScope.launch { repo.deleteStop(stopId); onDone() }
    fun toggleLock() = viewModelScope.launch { repo.toggleLock(stopId) }
    /** Lecture des instructions : ni le téléphone ni le code d'accès ne sont lus à voix haute. */
    fun readInstructions(s: StopEntity) = speaker.speak(listOfNotNull(s.addressLine, s.city, s.accessDetails.ifBlank { null }, s.instructions).joinToString(". "))
}

@Composable
fun StopDetailScreen(stopId: String, nav: NavHostController, vm: StopDetailViewModel = hiltViewModel()) {
    val s by vm.stop.collectAsStateWithLifecycle()
    val events by vm.events.collectAsStateWithLifecycle()
    val proofs by vm.proofs.collectAsStateWithLifecycle()
    val parcels by vm.parcels.collectAsStateWithLifecycle()
    val context = LocalContext.current
    var statusMenu by remember { mutableStateOf(false) }
    var confirmDelete by remember { mutableStateOf(false) }
    val st = s ?: return
    Scaffold(topBar = {
        LivareoTopBar(st.title, onBack = { nav.popBackStack() }) {
            IconButton(onClick = { nav.navigate(Routes.StopEdit(st.tourId, st.id)) }) { Icon(Icons.Filled.Edit, tr("Modifier", "Edit")) }
            IconButton(onClick = { confirmDelete = true }) { Icon(Icons.Filled.Delete, tr("Supprimer", "Delete")) }
        }
    }) { pad ->
        Column(Modifier.padding(pad).verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            SectionCard {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Column(Modifier.weight(1f)) {
                        Text(st.fullAddress, style = MaterialTheme.typography.titleMedium)
                        if (st.accessDetails.isNotBlank()) Text(st.accessDetails)
                        Text(st.geocodeQuality.label, style = MaterialTheme.typography.labelMedium, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                    StatusChip(st.status)
                }
                st.instructions?.let { Spacer(Modifier.height(8.dp)); Text("« $it »", style = MaterialTheme.typography.bodyMedium) }
                st.accessCode?.let { Text(tr("Code d'accès : ", "Access code: ") + it, style = MaterialTheme.typography.bodyMedium) }
                st.unassignedReason?.let { Spacer(Modifier.height(8.dp)); InfoBanner(it, kind = BannerKind.ERROR) }
                st.statusReason?.let { Text(tr("Motif : ", "Reason: ") + it, color = LocalStatusColors.current.danger) }
            }
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                OutlinedButton(onClick = { NavigationLauncher.launch(context, NavApp.GOOGLE_MAPS, st.navigationTarget, st.fullAddress) }, Modifier.weight(1f)) {
                    Icon(Icons.Filled.Navigation, null); Text(" Maps")
                }
                OutlinedButton(onClick = { NavigationLauncher.launch(context, NavApp.WAZE, st.navigationTarget, st.fullAddress) }, Modifier.weight(1f)) {
                    Icon(Icons.Filled.Navigation, null); Text(" Waze")
                }
                if (st.phone != null) OutlinedButton(onClick = { NavigationLauncher.call(context, st.phone) }, Modifier.weight(1f)) { Icon(Icons.Filled.Call, null); Text(tr(" Appeler", " Call")) }
            }
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                OutlinedButton(onClick = { vm.readInstructions(st) }, Modifier.weight(1f)) { Text(tr("Lire les instructions", "Read instructions")) }
                OutlinedButton(onClick = { vm.toggleLock() }, Modifier.weight(1f)) { Text(if (st.locked) tr("Déverrouiller", "Unlock") else tr("Verrouiller la position", "Lock position")) }
            }
            SectionCard(title = tr("Statut", "Status")) {
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    Button(onClick = { nav.navigate(Routes.Proof(st.id)) }, Modifier.weight(1f)) { Icon(Icons.Filled.CheckCircle, null); Text(tr(" Livré + preuve", " Delivered + proof")) }
                    Box {
                        OutlinedButton(onClick = { statusMenu = true }) { Text(tr("Autre statut", "Other status")) }
                        DropdownMenu(statusMenu, { statusMenu = false }) {
                            StopStatus.entries.filter { it != st.status }.forEach { stt ->
                                DropdownMenuItem(text = { Text(stt.label) }, onClick = { statusMenu = false; vm.setStatus(stt) })
                            }
                        }
                    }
                }
                if (st.status.retryable) TextButton(onClick = { vm.retry() }) { Icon(Icons.Filled.Replay, null); Text(tr(" Nouvelle tentative en fin de tournée", " Retry at the end of the route")) }
                Text(tr("Un statut enregistré par erreur peut être corrigé : l'historique conserve chaque changement.", "A wrong status can be corrected: history keeps every change."),
                    style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
            }
            SectionCard(title = tr("Colis", "Parcels")) {
                Text("${st.parcelCount} colis · " + tr("zone : ", "zone: ") + st.vehicleZone.label + (st.zoneDetail?.let { " ($it)" } ?: ""))
                parcels.forEach { p -> Text("• ${p.barcode}" + (if (p.loaded) tr(" · chargé", " · loaded") else "") + (if (p.deliveredScan) tr(" · scanné à la livraison", " · scanned at delivery") else "")) }
                TextButton(onClick = { nav.navigate(Routes.Barcode(st.tourId, "ASSIGN", st.id)) }) { Icon(Icons.Filled.QrCodeScanner, null); Text(tr(" Associer un code-barres", " Link a barcode")) }
            }
            if (proofs.isNotEmpty()) SectionCard(title = tr("Preuves de livraison", "Proofs of delivery")) {
                proofs.forEach { p ->
                    Text(p.timestamp.toLocalTimeText() + (p.recipientName?.let { " · $it" } ?: "") + (p.parcelsConfirmed?.let { " · $it colis" } ?: ""))
                    p.comment?.let { Text(it, style = MaterialTheme.typography.bodySmall) }
                    if (p.lat != null) Text("GPS %.5f, %.5f".format(p.lat, p.lng), style = MaterialTheme.typography.labelSmall)
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        p.photoPath?.let { AsyncImage(File(it), tr("Photo de preuve", "Proof photo"), Modifier.size(110.dp)) }
                        p.signaturePath?.let { AsyncImage(File(it), tr("Signature", "Signature"), Modifier.size(160.dp, 110.dp).background(Color.White)) }
                    }
                }
            }
            SectionCard(title = tr("Historique", "History")) {
                events.forEach { e ->
                    val label = when (e.type) {
                        "STATUS" -> "${StopStatus.entries.find { it.name == e.fromValue }?.label} → ${StopStatus.entries.find { it.name == e.toValue }?.label}"
                        "CREATED" -> tr("Créée", "Created"); "EDITED" -> tr("Modifiée", "Edited"); "PROOF" -> tr("Preuve enregistrée", "Proof saved")
                        "RETRY" -> tr("Nouvelle tentative", "Retry"); "PARCEL" -> tr("Colis associé ", "Parcel linked ") + e.toValue.orEmpty()
                        else -> e.type
                    }
                    Text(e.timestamp.toLocalTimeText() + " — " + label + (e.note?.let { " ($it)" } ?: ""), style = MaterialTheme.typography.bodySmall)
                }
            }
        }
    }
    if (confirmDelete) ConfirmDialog(tr("Supprimer cette livraison ?", "Delete this delivery?"), tr("Ses preuves et son historique seront supprimés.", "Proofs and history will be deleted."),
        tr("Supprimer", "Delete"), { vm.delete { nav.popBackStack() } }, { confirmDelete = false }, destructive = true)
}

// ============================================================ Écran 15 : signature et preuve de livraison

@HiltViewModel
class ProofViewModel @Inject constructor(
    savedState: SavedStateHandle,
    private val repo: TourRepository,
    private val storage: ProofStorage,
    private val location: LocationProvider,
    private val settings: SettingsRepository,
) : ViewModel() {
    val stopId: String = savedState.get<String>("stopId")!!
    val stop = repo.observeStop(stopId).stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), null)
    val photo = MutableStateFlow<File?>(null)
    var pendingPhoto: File? = null

    fun newPhotoUri(): Uri = storage.newPhotoFile(stopId).also { pendingPhoto = it }.let(storage::uriFor)
    fun photoTaken(ok: Boolean) {
        val f = pendingPhoto ?: return
        if (ok && f.exists() && f.length() > 0) { storage.compressPhoto(f); photo.value = f } else f.delete()
    }

    fun save(recipient: String, comment: String, parcels: Int?, signature: Bitmap?, onDone: () -> Unit) = viewModelScope.launch {
        val sigFile = signature?.let { storage.saveSignature(stopId, it) }
        val pos = if (settings.current().recordProofLocation) location.current() else null
        repo.saveProof(ProofEntity(stopId = stopId, signaturePath = sigFile?.path, photoPath = photo.value?.path, recipientName = recipient.ifBlank { null },
            lat = pos?.lat, lng = pos?.lng, comment = comment.ifBlank { null }, parcelsConfirmed = parcels))
        repo.updateStopStatus(stopId, StopStatus.DELIVERED, recipient.ifBlank { null }?.let { "Remis à $it" })
        onDone()
    }
}

@Composable
fun ProofScreen(stopId: String, nav: NavHostController, vm: ProofViewModel = hiltViewModel()) {
    val s by vm.stop.collectAsStateWithLifecycle()
    val photo by vm.photo.collectAsStateWithLifecycle()
    var recipient by remember { mutableStateOf("") }
    var comment by remember { mutableStateOf("") }
    var parcels by remember(s?.parcelCount) { mutableStateOf(s?.parcelCount?.toString().orEmpty()) }
    val strokes = remember { mutableStateListOf<List<Offset>>() }
    var current by remember { mutableStateOf<List<Offset>>(emptyList()) }
    var padSize by remember { mutableStateOf(androidx.compose.ui.unit.IntSize.Zero) }
    val takePicture = rememberLauncherForActivityResult(ActivityResultContracts.TakePicture()) { vm.photoTaken(it) }
    val cameraPerm = rememberPermissionLauncher(android.Manifest.permission.CAMERA) { if (it) takePicture.launch(vm.newPhotoUri()) }
    val density = LocalDensity.current
    Scaffold(topBar = { LivareoTopBar(tr("Preuve de livraison", "Proof of delivery"), onBack = { nav.popBackStack() }) }) { pad ->
        Column(Modifier.padding(pad).verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            s?.let { Text(it.title + " — " + it.fullAddress, style = MaterialTheme.typography.titleSmall) }
            LabeledField(recipient, { recipient = it }, tr("Nom du réceptionnaire", "Recipient name"))
            LabeledField(parcels, { parcels = it.filter(Char::isDigit).take(3) }, tr("Nombre de colis remis", "Parcels handed over"), keyboard = KeyboardType.Number,
                supporting = s?.let { if (parcels.toIntOrNull() != null && parcels.toIntOrNull() != it.parcelCount) tr("Attendu : ${it.parcelCount}", "Expected: ${it.parcelCount}") else null })
            Text(tr("Signature", "Signature"), style = MaterialTheme.typography.titleSmall)
            Box(
                Modifier.fillMaxWidth().height(200.dp).background(Color.White, MaterialTheme.shapes.medium)
                    .border(1.dp, MaterialTheme.colorScheme.outline, MaterialTheme.shapes.medium)
                    .semantics { contentDescription = "Zone de signature" }
                    .pointerInput(Unit) {
                        detectDragGestures(
                            onDragStart = { current = listOf(it) },
                            onDrag = { change, _ -> current = current + change.position },
                            onDragEnd = { strokes += current; current = emptyList() },
                        )
                    },
            ) {
                Canvas(Modifier.fillMaxWidth().height(200.dp)) {
                    padSize = androidx.compose.ui.unit.IntSize(size.width.toInt(), size.height.toInt())
                    (strokes + listOf(current)).forEach { pts ->
                        if (pts.size > 1) {
                            val path = Path().apply { moveTo(pts[0].x, pts[0].y); pts.drop(1).forEach { lineTo(it.x, it.y) } }
                            drawPath(path, Color(0xFF111827), style = Stroke(width = 3.dp.toPx(), cap = StrokeCap.Round, join = StrokeJoin.Round))
                        }
                    }
                }
                if (strokes.isEmpty() && current.isEmpty()) Text(tr("Signez ici", "Sign here"), Modifier.align(Alignment.Center), color = Color.Gray)
            }
            TextButton(onClick = { strokes.clear() }) { Icon(Icons.Filled.Draw, null); Text(tr(" Effacer la signature", " Clear signature")) }
            OutlinedButton(onClick = { cameraPerm() }, Modifier.fillMaxWidth()) { Icon(Icons.Filled.CameraAlt, null); Text(if (photo == null) tr(" Prendre une photo", " Take a photo") else tr(" Reprendre la photo", " Retake photo")) }
            photo?.let { AsyncImage(it, tr("Photo de preuve", "Proof photo"), Modifier.fillMaxWidth().height(200.dp)) }
            LabeledField(comment, { comment = it }, tr("Commentaire", "Comment"), singleLine = false)
            Text(tr("Date, heure et position GPS (si autorisée) sont ajoutées automatiquement. Les preuves restent stockées de façon privée sur l'appareil.", "Date, time and GPS position (if allowed) are added automatically."),
                style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
            Button(onClick = {
                val bmp = if (strokes.isEmpty() || padSize.width == 0) null else {
                    val b = Bitmap.createBitmap(padSize.width, padSize.height, Bitmap.Config.ARGB_8888)
                    val c = AndroidCanvas(b); c.drawColor(android.graphics.Color.WHITE)
                    val paint = AndroidPaint().apply { color = android.graphics.Color.BLACK; strokeWidth = with(density) { 3.dp.toPx() }; style = AndroidPaint.Style.STROKE; isAntiAlias = true; strokeCap = AndroidPaint.Cap.ROUND }
                    strokes.forEach { pts -> if (pts.size > 1) c.drawPath(AndroidPath().apply { moveTo(pts[0].x, pts[0].y); pts.drop(1).forEach { lineTo(it.x, it.y) } }, paint) }
                    b
                }
                vm.save(recipient, comment, parcels.toIntOrNull(), bmp) { nav.popBackStack() }
            }, Modifier.fillMaxWidth().height(56.dp), shape = MaterialTheme.shapes.large) { Text(tr("Valider la livraison", "Confirm delivery")) }
        }
    }
}

@Suppress("unused") private val keepIcons = listOf(Icons.Filled.Map)
