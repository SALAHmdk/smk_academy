package com.smktech.livareo.ui.screens

import android.location.Location
import android.view.WindowManager
import androidx.activity.ComponentActivity
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.selection.selectable
import androidx.compose.ui.semantics.Role
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Call
import androidx.compose.material.icons.filled.CheckCircle
import androidx.compose.material.icons.filled.DoorFront
import androidx.compose.material.icons.filled.Map
import androidx.compose.material.icons.filled.Navigation
import androidx.compose.material.icons.filled.PlayArrow
import androidx.compose.material.icons.filled.RecordVoiceOver
import androidx.compose.material.icons.filled.Report
import androidx.compose.material.icons.filled.Schedule
import androidx.compose.material.icons.filled.SkipNext
import androidx.compose.material.icons.filled.VolumeUp
import androidx.compose.material3.AlertDialog
import com.smktech.livareo.ui.components.Button
import androidx.compose.material3.DropdownMenu
import androidx.compose.material3.DropdownMenuItem
import androidx.compose.material3.IconButton
import androidx.compose.material3.Icon
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import com.smktech.livareo.ui.components.OutlinedButton
import androidx.compose.material3.RadioButton
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import com.smktech.livareo.ui.components.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.lifecycle.SavedStateHandle
import androidx.lifecycle.ViewModel
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewModelScope
import androidx.navigation.NavHostController
import com.smktech.livareo.data.db.StopEntity
import com.smktech.livareo.data.db.TourWithStops
import com.smktech.livareo.data.repo.AnnouncementDetail
import com.smktech.livareo.data.repo.LiveStop
import com.smktech.livareo.data.repo.SettingsRepository
import com.smktech.livareo.data.repo.TourRepository
import com.smktech.livareo.domain.model.DeadlineRisk
import com.smktech.livareo.domain.model.LatLng
import com.smktech.livareo.domain.model.StopStatus
import com.smktech.livareo.domain.model.TourStatus
import com.smktech.livareo.domain.optimization.haversineMeters
import com.smktech.livareo.platform.Haptics
import com.smktech.livareo.platform.LocationProvider
import com.smktech.livareo.platform.NavApp
import com.smktech.livareo.platform.NavigationLauncher
import com.smktech.livareo.platform.Notifier
import com.smktech.livareo.platform.Speaker
import com.smktech.livareo.ui.components.BannerKind
import com.smktech.livareo.ui.components.BigActionButton
import com.smktech.livareo.ui.components.EmptyState
import com.smktech.livareo.ui.components.InfoBanner
import com.smktech.livareo.ui.components.LivareoTopBar
import com.smktech.livareo.ui.components.RiskBadge
import com.smktech.livareo.ui.components.SectionCard
import com.smktech.livareo.ui.components.formatKm
import com.smktech.livareo.ui.components.tr
import com.smktech.livareo.ui.navigation.Routes
import com.smktech.livareo.ui.theme.LocalStatusColors
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.Job
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.isActive
import kotlinx.coroutines.launch
import java.time.Instant
import java.time.ZoneId
import java.time.format.DateTimeFormatter
import javax.inject.Inject

data class DriverUi(val tour: TourWithStops? = null, val live: List<LiveStop> = emptyList(), val next: LiveStop? = null, val position: LatLng? = null)

@HiltViewModel
class DriverViewModel @Inject constructor(
    savedState: SavedStateHandle,
    private val repo: TourRepository,
    private val settingsRepo: SettingsRepository,
    private val location: LocationProvider,
    private val speaker: Speaker,
    private val haptics: Haptics,
    private val notifier: Notifier,
) : ViewModel() {
    private val tourId: String = savedState.get<String>("tourId")!!
    private val now = MutableStateFlow(System.currentTimeMillis())
    private val position = MutableStateFlow<LatLng?>(null)
    val settings = settingsRepo.settings.stateIn(viewModelScope, SharingStarted.Eagerly, null)
    val ui: StateFlow<DriverUi> = combine(repo.observeTour(tourId), now, position, settingsRepo.settings) { tw, t, pos, s ->
        if (tw == null) return@combine DriverUi()
        val live = repo.liveSchedule(tw, t, s.alertFirstMin)
        DriverUi(tw, live, live.firstOrNull { !it.stop.status.isFinal }, pos)
    }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), DriverUi())

    private var trackingJob: Job? = null
    private var lastFix: Location? = null
    private var announcedStopId: String? = null
    /** Alertes déjà envoyées : « stopId:seuil » pour ne jamais répéter la même alerte. */
    private val alerted = mutableSetOf<String>()

    init {
        viewModelScope.launch { while (isActive) { delay(30_000); now.value = System.currentTimeMillis() } }
        viewModelScope.launch {
            ui.collect { u ->
                val next = u.next ?: return@collect
                if (u.tour?.tour?.status == TourStatus.IN_PROGRESS && next.stop.id != announcedStopId) {
                    announcedStopId = next.stop.id
                    announce(next.stop, u.tour.ordered.indexOf(next.stop) + 1)
                }
                checkAlerts(u)
            }
        }
    }

    private fun checkAlerts(u: DriverUi) {
        val s = settings.value ?: return
        if (u.tour?.tour?.status != TourStatus.IN_PROGRESS) return
        u.live.filter { !it.stop.status.isFinal && it.minutesToDeadline != null }.forEach { ls ->
            val m = ls.minutesToDeadline!!
            val level = when {
                m < 0 -> "late"
                m <= s.alertSecondMin -> "${s.alertSecondMin}"
                m <= s.alertFirstMin -> "${s.alertFirstMin}"
                else -> null
            } ?: return@forEach
            val key = "${ls.stop.id}:$level"
            if (!alerted.add(key)) return@forEach
            val title = if (level == "late") "En retard : ${ls.stop.addressLine}" else "Échéance dans $m min : ${ls.stop.addressLine}"
            val text = if (level == "late") "L'heure limite est dépassée de ${-m} min selon l'estimation actuelle. Prévenez le client ou réoptimisez."
            else "Arrivée estimée proche de l'heure limite. Pensez à réoptimiser ou à prioriser cet arrêt."
            if (s.notificationsEnabled) notifier.alert(key.hashCode(), title, text)
            haptics.tick(strong = true)
            if (!s.silentMode) speaker.speak(if (level == "late") "Attention, arrêt en retard : ${ls.stop.addressLine}." else "Attention, échéance dans $m minutes pour ${ls.stop.addressLine}.")
        }
    }

    /** Annonce vocale : adresse, créneau et colis — jamais le nom, le téléphone ni le code d'accès. */
    private fun announce(s: StopEntity, number: Int) {
        val set = settings.value ?: return
        if (!set.voiceEnabled || set.silentMode) return
        val parts = mutableListOf("Prochain arrêt, numéro $number : ${s.addressLine}${s.city?.let { ", $it" } ?: ""}.")
        if (set.voiceDetail != AnnouncementDetail.MINIMAL) {
            s.window.describe().takeIf { it.isNotBlank() }?.let { parts += "Créneau : $it." }
            if (s.parcelCount > 1) parts += "${s.parcelCount} colis."
        }
        if (set.voiceDetail == AnnouncementDetail.DETAILED) {
            s.accessDetails.takeIf { it.isNotBlank() }?.let { parts += it.replace("Bât.", "Bâtiment").replace("Appt", "appartement") + "." }
            if (s.vehicleZone.name != "NONE") parts += "Zone ${s.vehicleZone.label}."
        }
        speaker.speak(parts.joinToString(" "))
        if (set.repeatAddress) viewModelScope.launch { delay(6_000); speaker.speak(s.addressLine) }
    }

    fun repeatAddress() { ui.value.next?.stop?.let { speaker.speak("${it.addressLine}${it.city?.let { c -> ", $c" } ?: ""}") } }
    fun readInstructions() { ui.value.next?.stop?.let { s -> speaker.speak(listOfNotNull(s.accessDetails.ifBlank { null }, s.instructions).joinToString(". ").ifBlank { "Aucune instruction." }) } }

    fun startTour() = viewModelScope.launch { repo.setStatus(tourId, TourStatus.IN_PROGRESS); haptics.tick() }
    fun resumeTour() = viewModelScope.launch { repo.setStatus(tourId, TourStatus.IN_PROGRESS) }
    fun pauseTour() = viewModelScope.launch { repo.setStatus(tourId, TourStatus.PAUSED) }

    fun setStatus(stop: StopEntity, status: StopStatus, reason: String? = null) = viewModelScope.launch {
        repo.updateStopStatus(stop.id, status, reason); haptics.tick(strong = status == StopStatus.DELIVERED)
    }

    /** Suivi de position uniquement pendant que le mode livreur est ouvert et la tournée en cours. */
    fun startTracking() {
        if (trackingJob != null || !location.hasPermission()) return
        trackingJob = viewModelScope.launch {
            location.updates(10_000).collect { loc ->
                val tw = ui.value.tour
                if (tw == null || tw.tour.status != TourStatus.IN_PROGRESS) { lastFix = null; return@collect }
                position.value = LatLng(loc.latitude, loc.longitude)
                val prev = lastFix
                if (loc.accuracy <= 50f) {
                    if (prev != null) {
                        val d = haversineMeters(LatLng(prev.latitude, prev.longitude), LatLng(loc.latitude, loc.longitude))
                        val dt = (loc.time - prev.time) / 1000.0
                        // Ignore les sauts GPS incohérents (> 200 km/h) et le bruit à l'arrêt.
                        if (d > 15 && dt > 0 && d / dt < 55) repo.addMeasuredDistance(tourId, d)
                    }
                    lastFix = loc
                }
                if (tw.remaining == 0) stopTracking()
            }
        }
    }

    fun stopTracking() { trackingJob?.cancel(); trackingJob = null; lastFix = null }

    override fun onCleared() { stopTracking(); speaker.stop() }

    suspend fun distanceTo(stop: StopEntity): Double? = (position.value ?: location.current())?.let { p -> stop.position?.let { haversineMeters(p, it) } }
}

private val hhmm = DateTimeFormatter.ofPattern("HH:mm")
private fun Long.hm() = Instant.ofEpochMilli(this).atZone(ZoneId.systemDefault()).format(hhmm)

private val problemStatuses = listOf(StopStatus.ABSENT, StopStatus.WRONG_ADDRESS, StopStatus.REFUSED, StopStatus.NO_ACCESS, StopStatus.POSTPONED, StopStatus.RETURN_DEPOT)

/** Écran 13 : mode livreur, grands boutons et informations essentielles. */
@Composable
fun DriverScreen(tourId: String, nav: NavHostController, vm: DriverViewModel = hiltViewModel()) {
    val ui by vm.ui.collectAsStateWithLifecycle()
    val settings by vm.settings.collectAsStateWithLifecycle()
    val context = LocalContext.current
    val status = LocalStatusColors.current
    var problem by remember { mutableStateOf(false) }
    val locPerm = rememberPermissionLauncher(android.Manifest.permission.ACCESS_FINE_LOCATION) { if (it) vm.startTracking() }
    val notifPerm = rememberPermissionLauncher(if (android.os.Build.VERSION.SDK_INT >= 33) android.Manifest.permission.POST_NOTIFICATIONS else android.Manifest.permission.VIBRATE) {}
    DisposableEffect(Unit) {
        vm.startTracking()
        val window = (context as? ComponentActivity)?.window
        window?.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)
        onDispose { vm.stopTracking(); window?.clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON) }
    }
    val tw = ui.tour
    Scaffold(topBar = {
        LivareoTopBar(tr("Mode livreur", "Driver mode"), onBack = { nav.popBackStack() }) {
            IconButton(onClick = { nav.navigate(Routes.TourMap(tourId)) }) { Icon(Icons.Filled.Map, tr("Carte", "Map")) }
        }
    }) { pad ->
        if (tw == null) return@Scaffold
        Column(Modifier.fillMaxSize().padding(pad).verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            val done = tw.stops.count { it.status.isFinal }
            Text(tr("$done / ${tw.total} arrêts traités", "$done / ${tw.total} stops done") + " · " + formatKm(tw.tour.measuredDistanceM) + tr(" parcourus (mesurés)", " driven (measured)"),
                style = MaterialTheme.typography.labelLarge)
            LinearProgressIndicator(progress = { tw.progress }, modifier = Modifier.fillMaxWidth())
            when (tw.tour.status) {
                TourStatus.DRAFT, TourStatus.PLANNED -> {
                    if (tw.tour.lastOptimizedAt == null) InfoBanner(tr("Tournée non optimisée : l'ordre de saisie sera suivi.", "Route not optimised: entry order will be used."), kind = BannerKind.WARNING)
                    BigActionButton(tr("Démarrer la tournée", "Start route"), Icons.Filled.PlayArrow, { vm.startTour(); locPerm(); notifPerm() }, Modifier.fillMaxWidth())
                    Text(tr("La position n'est suivie que pendant la tournée, écran du mode livreur ouvert, pour mesurer la distance et estimer les retards. Elle s'arrête en fin de tournée.",
                        "Location is only tracked during the route while driver mode is open, to measure distance and estimate delays. It stops at the end."), style = MaterialTheme.typography.bodySmall)
                }
                TourStatus.PAUSED -> BigActionButton(tr("Reprendre la tournée", "Resume route"), Icons.Filled.PlayArrow, { vm.resumeTour() }, Modifier.fillMaxWidth())
                else -> {}
            }
            val next = ui.next
            if (next == null) {
                EmptyState(Icons.Filled.CheckCircle, tr("Tournée terminée", "Route complete"),
                    tr("Tous les arrêts ont été traités. Le suivi de position est arrêté.", "All stops are done. Location tracking has stopped."),
                    action = { Button(onClick = { nav.popBackStack() }) { Text(tr("Retour à la tournée", "Back to route")) } })
                val failed = tw.stops.filter { it.status.isFailure }
                if (failed.isNotEmpty()) InfoBanner(tr("${failed.size} échec(s) : ouvrez la tournée pour programmer une nouvelle tentative.", "${failed.size} failure(s): open the route to schedule a retry."), kind = BannerKind.WARNING)
                return@Column
            }
            val st = next.stop
            val number = tw.ordered.indexOf(st) + 1
            SectionCard {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Text("$number", fontSize = 40.sp, fontWeight = FontWeight.ExtraBold, color = MaterialTheme.colorScheme.primary, modifier = Modifier.padding(end = 12.dp))
                    Column(Modifier.weight(1f)) {
                        Text(st.addressLine, style = MaterialTheme.typography.headlineSmall)
                        Text(listOfNotNull(st.postcode, st.city).joinToString(" "), style = MaterialTheme.typography.titleMedium)
                        st.customerName?.let { Text(it, style = MaterialTheme.typography.bodyLarge) }
                    }
                }
                if (st.accessDetails.isNotBlank()) Text(st.accessDetails, style = MaterialTheme.typography.titleMedium)
                st.accessCode?.let { Text(tr("Code : ", "Code: ") + it, style = MaterialTheme.typography.titleMedium) }
                st.instructions?.let { Text("« $it »", style = MaterialTheme.typography.bodyLarge) }
                Spacer(Modifier.height(4.dp))
                Row(horizontalArrangement = Arrangement.spacedBy(12.dp), verticalAlignment = Alignment.CenterVertically) {
                    next.etaEpoch?.let { Text("ETA ${it.hm()}", style = MaterialTheme.typography.titleMedium) }
                    st.window.describe().takeIf { it.isNotBlank() }?.let { Row(verticalAlignment = Alignment.CenterVertically) { Icon(Icons.Filled.Schedule, null); Text(" $it") } }
                    if (next.risk != DeadlineRisk.NONE) RiskBadge(next.risk, next.minutesToDeadline)
                }
                Text("${st.parcelCount} colis · " + tr("zone ", "zone ") + st.vehicleZone.label + (st.zoneDetail?.let { " ($it)" } ?: "") +
                    (ui.position?.let { p -> st.position?.let { s -> " · " + formatKm(haversineMeters(p, s)) + tr(" à vol d'oiseau", " straight line") } } ?: ""),
                    style = MaterialTheme.typography.bodyMedium)
                if (st.position == null) InfoBanner(tr("Adresse non géolocalisée : la navigation utilisera le texte de l'adresse.", "Address not geocoded: navigation will use the address text."), kind = BannerKind.WARNING)
            }
            // Navigation directe : Waze ou Google Maps (circulation en temps réel), sans menu intermédiaire.
            fun go(app: NavApp) {
                if (!NavigationLauncher.launch(context, app, st.navigationTarget, st.fullAddress)) android.widget.Toast.makeText(context, "Aucune application de navigation trouvée", android.widget.Toast.LENGTH_LONG).show()
            }
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                BigActionButton("Waze", Icons.Filled.Navigation, { go(NavApp.WAZE) }, Modifier.weight(1f))
                BigActionButton("Maps", Icons.Filled.Navigation, { go(NavApp.GOOGLE_MAPS) }, Modifier.weight(1f))
            }
            BigActionButton(tr("Livré", "Delivered"), Icons.Filled.CheckCircle, {
                if (settings?.quickDelivery != false) {
                    vm.setStatus(st, StopStatus.DELIVERED)
                    android.widget.Toast.makeText(context, "Arrêt $number livré", android.widget.Toast.LENGTH_SHORT).show()
                } else nav.navigate(Routes.Proof(st.id))
            }, Modifier.fillMaxWidth(), container = status.success, content = status.onStatus)
            if (settings?.quickDelivery != false) TextButton(onClick = { nav.navigate(Routes.Proof(st.id)) }) { Text(tr("Livré avec photo ou signature", "Delivered with photo or signature")) }
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                BigActionButton(tr("Absent", "Absent"), Icons.Filled.DoorFront, { vm.setStatus(st, StopStatus.ABSENT) }, Modifier.weight(1f), container = status.warning, content = status.onStatus)
                BigActionButton(tr("Reporter", "Postpone"), Icons.Filled.SkipNext, { vm.setStatus(st, StopStatus.POSTPONED) }, Modifier.weight(1f), container = MaterialTheme.colorScheme.secondaryContainer, content = MaterialTheme.colorScheme.onSecondaryContainer)
            }
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                OutlinedButton(onClick = { st.phone?.let { NavigationLauncher.call(context, it) } }, enabled = st.phone != null, modifier = Modifier.weight(1f).height(56.dp)) { Icon(Icons.Filled.Call, null); Text(tr(" Appeler", " Call")) }
                OutlinedButton(onClick = { problem = true }, Modifier.weight(1f).height(56.dp)) { Icon(Icons.Filled.Report, null); Text(tr(" Problème", " Problem")) }
            }
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                OutlinedButton(onClick = vm::readInstructions, Modifier.weight(1f).height(56.dp), enabled = settings?.voiceEnabled == true) { Icon(Icons.Filled.RecordVoiceOver, null); Text(tr(" Instructions", " Instructions")) }
                OutlinedButton(onClick = vm::repeatAddress, Modifier.weight(1f).height(56.dp), enabled = settings?.voiceEnabled == true) { Icon(Icons.Filled.VolumeUp, null); Text(tr(" Répéter", " Repeat")) }
            }
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                TextButton(onClick = {
                    val rest = tw.ordered.filter { !it.status.isFinal }.map { it.navigationTarget to it.fullAddress }
                    NavigationLauncher.launchRoute(context, rest)
                }) { Text(tr("Trafic", "Traffic")) }
                TextButton(onClick = { nav.navigate(Routes.Optimize(tourId)) }) { Text(tr("Réoptimiser", "Re-optimise")) }
                TextButton(onClick = { nav.navigate(Routes.StopDetail(st.id)) }) { Text(tr("Fiche", "Details")) }
                if (tw.tour.status == TourStatus.IN_PROGRESS) TextButton(onClick = vm::pauseTour) { Text(tr("Pause", "Pause")) }
            }
            val after = ui.live.filter { !it.stop.status.isFinal }.drop(1).take(3)
            if (after.isNotEmpty()) SectionCard(title = tr("Ensuite", "Next")) {
                after.forEach { ls ->
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Text("${tw.ordered.indexOf(ls.stop) + 1}. ${ls.stop.addressLine}", Modifier.weight(1f), maxLines = 1)
                        ls.etaEpoch?.let { Text(it.hm(), style = MaterialTheme.typography.labelMedium) }
                        if (ls.risk != DeadlineRisk.NONE) RiskBadge(ls.risk, ls.minutesToDeadline)
                    }
                }
                Text(tr("Heures estimées sans trafic temps réel.", "Estimated times, no live traffic."), style = MaterialTheme.typography.labelSmall)
            }
        }
        if (problem && ui.next != null) ProblemDialog(onDismiss = { problem = false }) { s, comment -> problem = false; vm.setStatus(ui.next!!.stop, s, comment) }
    }
}

@Composable
fun ProblemDialog(onDismiss: () -> Unit, onConfirm: (StopStatus, String?) -> Unit) {
    var choice by remember { mutableStateOf(StopStatus.ABSENT) }
    var comment by remember { mutableStateOf("") }
    AlertDialog(
        onDismissRequest = onDismiss,
        title = { Text(tr("Signaler un problème", "Report a problem")) },
        text = {
            Column {
                problemStatuses.forEach { s ->
                    Row(
                        Modifier.fillMaxWidth().height(48.dp).selectable(selected = choice == s, role = Role.RadioButton, onClick = { choice = s }),
                        verticalAlignment = Alignment.CenterVertically,
                    ) { RadioButton(choice == s, onClick = null); Text(s.label, Modifier.padding(start = 8.dp)) }
                }
                com.smktech.livareo.ui.components.LabeledField(comment, { comment = it }, tr("Commentaire (facultatif)", "Comment (optional)"), singleLine = false)
            }
        },
        confirmButton = { Button(onClick = { onConfirm(choice, comment.ifBlank { null }) }) { Text(tr("Enregistrer", "Save")) } },
        dismissButton = { TextButton(onClick = onDismiss) { Text(tr("Annuler", "Cancel")) } },
    )
}

