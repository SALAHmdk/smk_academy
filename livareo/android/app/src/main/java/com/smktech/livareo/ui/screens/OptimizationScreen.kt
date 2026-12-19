package com.smktech.livareo.ui.screens

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Check
import com.smktech.livareo.ui.components.Button
import com.smktech.livareo.ui.components.FilterChip
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import com.smktech.livareo.ui.components.OutlinedButton
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.lifecycle.SavedStateHandle
import androidx.lifecycle.ViewModel
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewModelScope
import androidx.navigation.NavHostController
import com.smktech.livareo.data.repo.OptimizationProposal
import com.smktech.livareo.data.repo.SettingsRepository
import com.smktech.livareo.data.repo.TourRepository
import com.smktech.livareo.domain.model.OptimizationMode
import com.smktech.livareo.platform.LocationProvider
import com.smktech.livareo.ui.components.BannerKind
import com.smktech.livareo.ui.components.InfoBanner
import com.smktech.livareo.ui.components.LivareoTopBar
import com.smktech.livareo.ui.components.SectionCard
import com.smktech.livareo.ui.components.SkeletonBlock
import com.smktech.livareo.ui.components.StatTile
import com.smktech.livareo.ui.components.formatDuration
import com.smktech.livareo.ui.components.formatKm
import com.smktech.livareo.ui.components.tr
import com.smktech.livareo.ui.theme.LocalStatusColors
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import java.time.Instant
import java.time.ZoneId
import java.time.format.DateTimeFormatter
import javax.inject.Inject

data class OptimizationUi(
    val mode: OptimizationMode? = null,
    val running: Boolean = false,
    val proposal: OptimizationProposal? = null,
    val error: String? = null,
    val applying: Boolean = false,
    val applied: Boolean = false,
)

@HiltViewModel
class OptimizationViewModel @Inject constructor(
    savedState: SavedStateHandle,
    private val repo: TourRepository,
    settings: SettingsRepository,
    private val location: LocationProvider,
) : ViewModel() {
    val tourId: String = savedState.get<String>("tourId")!!
    val tour = repo.observeTour(tourId).stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), null)
    val settings = settings.settings.stateIn(viewModelScope, SharingStarted.Eagerly, null)
    private val _ui = MutableStateFlow(OptimizationUi())
    val ui = _ui.asStateFlow()

    init {
        viewModelScope.launch { repo.getTour(tourId)?.let { t -> _ui.update { it.copy(mode = it.mode ?: t.tour.optimizationMode) } } }
    }

    fun setMode(m: OptimizationMode) = _ui.update { it.copy(mode = m, proposal = null, error = null) }

    fun run() {
        val mode = _ui.value.mode ?: OptimizationMode.BALANCED
        _ui.update { it.copy(running = true, error = null, proposal = null) }
        viewModelScope.launch {
            runCatching {
                val pos = if (location.hasPermission()) location.current() else null
                withContext(Dispatchers.Default) { repo.prepareOptimization(tourId, mode, pos) }
            }.onSuccess { p -> _ui.update { it.copy(running = false, proposal = p) } }
                .onFailure { e -> _ui.update { it.copy(running = false, error = e.message ?: "Erreur inconnue") } }
        }
    }

    fun apply() {
        val p = _ui.value.proposal ?: return
        _ui.update { it.copy(applying = true) }
        viewModelScope.launch {
            repo.setMode(tourId, _ui.value.mode ?: OptimizationMode.BALANCED)
            runCatching { repo.applyOptimization(p) }
                .onSuccess { _ui.update { it.copy(applying = false, applied = true) } }
                .onFailure { e -> _ui.update { it.copy(applying = false, error = e.message) } }
        }
    }
}

private val hm = DateTimeFormatter.ofPattern("HH:mm")
private fun clock(epoch: Long) = Instant.ofEpochMilli(epoch).atZone(ZoneId.systemDefault()).format(hm)

/** Écran 12 : résultat d'optimisation, présenté avant validation. */
@Composable
fun OptimizationScreen(tourId: String, nav: NavHostController, vm: OptimizationViewModel = hiltViewModel()) {
    val ui by vm.ui.collectAsStateWithLifecycle()
    val tw by vm.tour.collectAsStateWithLifecycle()
    val settings by vm.settings.collectAsStateWithLifecycle()
    val status = LocalStatusColors.current
    LaunchedEffect(ui.applied) { if (ui.applied) nav.popBackStack() }
    Scaffold(topBar = { LivareoTopBar(tr("Optimisation", "Optimisation"), onBack = { nav.popBackStack() }) }) { pad ->
        LazyColumn(Modifier.fillMaxSize().padding(pad).padding(horizontal = 16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            item {
                SectionCard(title = tr("Mode d'optimisation", "Optimisation mode")) {
                    FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        OptimizationMode.entries.forEach { m ->
                            FilterChip(selected = ui.mode == m, onClick = { vm.setMode(m) }, label = { Text(m.label) })
                        }
                    }
                    ui.mode?.let { Text(it.description, style = MaterialTheme.typography.bodySmall) }
                    val t = tw
                    if (t != null) {
                        val pending = t.stops.count { !it.status.isFinal }
                        Text(
                            tr("$pending arrêt(s) à planifier", "$pending stop(s) to plan") +
                                if (t.tour.isActive) tr(" · tournée en cours : arrêts terminés conservés, départ depuis votre position", " · in progress: completed stops kept, start from your position") else "",
                            style = MaterialTheme.typography.labelMedium,
                        )
                    }
                    Button(onClick = vm::run, enabled = !ui.running && tw?.stops?.any { !it.status.isFinal } == true, modifier = Modifier.fillMaxWidth()) {
                        Text(if (ui.proposal == null) tr("Calculer l'itinéraire", "Compute route") else tr("Recalculer", "Recompute"))
                    }
                }
            }
            if (settings?.usesDemoOsrm == true) item {
                InfoBanner(tr("Calcul routier via le serveur OSRM public de démonstration : réservé aux tests, sans garantie de disponibilité. Configurez votre serveur dans Réglages.",
                    "Road routing uses the public OSRM demo server: tests only. Configure your own server in Settings."), kind = BannerKind.WARNING)
            }
            if (ui.running) item {
                Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    LinearProgressIndicator(Modifier.fillMaxWidth())
                    Text(tr("Calcul des temps de trajet et de l'ordre optimal…", "Computing travel times and best order…"))
                    SkeletonBlock(90.dp); SkeletonBlock(140.dp)
                }
            }
            ui.error?.let { e -> item { InfoBanner(e, kind = BannerKind.ERROR) } }
            val p = ui.proposal
            if (p != null) {
                val r = p.result
                val s = r.schedule
                if (r.approximate) item {
                    InfoBanner(tr("Classement approximatif : les temps sont estimés à vol d'oiseau (pas de réseau routier disponible). Recalculez dès que la connexion revient.",
                        "Approximate ranking: times estimated as the crow flies (no road network available). Recompute once online."), kind = BannerKind.WARNING)
                }
                item {
                    SectionCard(title = tr("Itinéraire proposé", "Proposed route")) {
                        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                            StatTile(tr("Distance", "Distance"), formatKm(s.totalDistance), Modifier.weight(1f))
                            StatTile(tr("Conduite", "Driving"), formatDuration(s.drivingSec), Modifier.weight(1f))
                        }
                        Spacer(Modifier.height(8.dp))
                        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                            StatTile(tr("Durée totale", "Total time"), formatDuration(s.endSec), Modifier.weight(1f), hint = tr("arrêts et attentes inclus", "stops & waits incl."))
                            StatTile(tr("Fin estimée", "Estimated end"), clock(p.departureEpochMs + s.endSec * 1000L), Modifier.weight(1f))
                        }
                        Text(tr("Planifiés : ${r.orderedIds.size} · non planifiés : ${r.unassigned.size}", "Planned: ${r.orderedIds.size} · unplanned: ${r.unassigned.size}"),
                            style = MaterialTheme.typography.labelMedium)
                        if (s.waitingSec > 0) Text(tr("Attente avant créneaux : ", "Waiting for windows: ") + formatDuration(s.waitingSec), style = MaterialTheme.typography.bodySmall)
                        if (s.breakSec > 0) Text(tr("Pause incluse : ", "Break included: ") + formatDuration(s.breakSec), style = MaterialTheme.typography.bodySmall)
                        if (s.softLatenessSec > 0) Text(tr("Préférences horaires non tenues : ", "Missed time preferences: ") + formatDuration(s.softLatenessSec), color = status.warning, style = MaterialTheme.typography.bodySmall)
                        Text(tr("Moteur : ", "Engine: ") + r.provider + " · " + p.matrixSource + " · ${r.elapsedMs} ms", style = MaterialTheme.typography.labelSmall)
                        Text(tr("Sans trafic temps réel : les heures sont des estimations.", "No live traffic: times are estimates."), style = MaterialTheme.typography.labelSmall)
                    }
                }
                val init = r.initialSchedule
                if (init != null) item {
                    SectionCard(title = tr("Gain par rapport à l'ordre de saisie", "Savings vs entry order")) {
                        val dKm = init.totalDistance - s.totalDistance
                        val dSec = init.endSec - s.endSec
                        Text(tr("Ordre initial : ", "Initial order: ") + formatKm(init.totalDistance) + " · " + formatDuration(init.endSec))
                        Text(
                            if (dKm >= 0) tr("Économie : ", "Saved: ") + formatKm(dKm) + " · " + formatDuration(dSec.coerceAtLeast(0))
                            else tr("Distance supplémentaire : ", "Extra distance: ") + formatKm(-dKm) + tr(" (contraintes horaires prioritaires)", " (time constraints first)"),
                            style = MaterialTheme.typography.titleMedium, color = if (dKm >= 0) status.success else status.warning,
                        )
                        val perKm = p.fuelCostPerKm
                        if (perKm != null && p.consumptionL100 != null) {
                            val liters = s.totalDistance / 1000.0 * p.consumptionL100 / 100.0
                            Text(tr("Carburant estimé : ", "Estimated fuel: ") + "%.1f L · %.2f €".format(liters, s.totalDistance / 1000.0 * perKm), style = MaterialTheme.typography.bodyMedium)
                            if (dKm > 0) Text(tr("Économie carburant estimée : ", "Estimated fuel saving: ") + "%.2f €".format(dKm / 1000.0 * perKm), color = status.success)
                        } else {
                            Text(tr("Renseignez la consommation et le prix du carburant dans Profil & véhicule pour estimer le coût.", "Set consumption and fuel price in Profile & vehicle to estimate cost."), style = MaterialTheme.typography.bodySmall)
                        }
                    }
                }
                if (r.unassigned.isNotEmpty()) item {
                    SectionCard(title = tr("Arrêts impossibles à planifier (${r.unassigned.size})", "Stops that cannot be planned (${r.unassigned.size})")) {
                        Text(tr("Ces arrêts ne sont pas supprimés : ils restent en fin de liste avec la raison indiquée.", "These stops are not deleted: they stay at the end with the reason shown."), style = MaterialTheme.typography.bodySmall)
                        r.unassigned.forEach { u ->
                            val st = p.stopsById[u.stopId]
                            Column(Modifier.padding(vertical = 4.dp)) {
                                Text(st?.title ?: u.stopId, style = MaterialTheme.typography.titleSmall)
                                Text(u.reason.label + if (u.detail.isNotBlank()) " — ${u.detail}" else "", color = status.danger, style = MaterialTheme.typography.bodySmall)
                                Text(tr("Solution : ", "Fix: ") + u.reason.suggestion, style = MaterialTheme.typography.bodySmall)
                            }
                        }
                    }
                }
                if (r.notes.isNotEmpty()) item { r.notes.forEach { InfoBanner(it) } }
                if (p.bigMoves.isNotEmpty()) item {
                    SectionCard(title = tr("Changements importants", "Major changes")) {
                        p.bigMoves.take(15).forEach { (st, ranks) -> Text("${st.title} : ${ranks.first} → ${ranks.second}", style = MaterialTheme.typography.bodySmall) }
                        if (p.bigMoves.size > 15) Text("… +${p.bigMoves.size - 15}")
                    }
                }
                item {
                    SectionCard(title = tr("Ordre proposé", "Proposed order")) {
                        val timings = s.timings.associateBy { it.stopId }
                        r.orderedIds.forEachIndexed { i, id ->
                            val st = p.stopsById[id] ?: return@forEachIndexed
                            val t = timings[id]
                            Row(Modifier.fillMaxWidth().padding(vertical = 2.dp)) {
                                Text("${i + 1}.", Modifier.padding(end = 8.dp), style = MaterialTheme.typography.labelLarge)
                                Column(Modifier.weight(1f)) {
                                    Text(st.title, style = MaterialTheme.typography.bodyMedium, maxLines = 1)
                                    val late = t?.lateSec ?: 0
                                    Text(
                                        listOfNotNull(t?.let { "ETA " + clock(p.departureEpochMs + it.arrival * 1000L) }, st.window.describe().ifBlank { null },
                                            if (late > 0) tr("retard ", "late ") + formatDuration(late) else null, if (st.locked) tr("verrouillé", "locked") else null).joinToString(" · "),
                                        style = MaterialTheme.typography.labelSmall, color = if (late > 0) status.danger else MaterialTheme.colorScheme.onSurfaceVariant,
                                    )
                                }
                            }
                        }
                    }
                }
                item {
                    Row(Modifier.fillMaxWidth().padding(bottom = 24.dp), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        OutlinedButton(onClick = { nav.popBackStack() }, Modifier.weight(1f)) { Text(tr("Garder l'ordre actuel", "Keep current order")) }
                        Button(onClick = vm::apply, enabled = !ui.applying, modifier = Modifier.weight(1f)) {
                            androidx.compose.material3.Icon(Icons.Filled.Check, null); Text(tr(" Valider", " Accept"))
                        }
                    }
                }
            } else if (!ui.running) item {
                InfoBanner(tr("Les arrêts sans coordonnées, les créneaux impossibles et les dépassements de capacité seront listés avec leur raison : aucun arrêt n'est supprimé silencieusement.",
                    "Stops without coordinates, impossible windows and capacity overflows are listed with their reason: nothing is silently dropped."))
            }
        }
    }
}

