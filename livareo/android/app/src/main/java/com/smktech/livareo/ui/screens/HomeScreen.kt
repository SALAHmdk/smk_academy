package com.smktech.livareo.ui.screens

import kotlinx.coroutines.launch
import androidx.compose.material3.Button
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Add
import androidx.compose.material.icons.filled.CloudOff
import androidx.compose.material.icons.filled.DocumentScanner
import androidx.compose.material.icons.filled.LocalShipping
import androidx.compose.material.icons.filled.Route
import androidx.compose.material.icons.filled.UploadFile
import androidx.compose.material3.AssistChip
import androidx.compose.material3.Icon
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.lifecycle.ViewModel
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewModelScope
import androidx.navigation.NavHostController
import com.smktech.livareo.data.db.TourWithStops
import com.smktech.livareo.data.db.toLocalTimeText
import com.smktech.livareo.data.repo.LiveStop
import com.smktech.livareo.data.repo.SettingsRepository
import com.smktech.livareo.data.repo.TourRepository
import com.smktech.livareo.domain.model.DeadlineRisk
import com.smktech.livareo.domain.model.Priority
import com.smktech.livareo.platform.Connectivity
import com.smktech.livareo.ui.components.BigActionButton
import com.smktech.livareo.ui.components.BrandTopBar
import com.smktech.livareo.ui.components.EmptyState
import com.smktech.livareo.ui.components.InfoBanner
import com.smktech.livareo.ui.components.BannerKind
import com.smktech.livareo.ui.components.SectionCard
import com.smktech.livareo.ui.components.StatTile
import com.smktech.livareo.ui.components.formatKm
import com.smktech.livareo.ui.components.tr
import com.smktech.livareo.ui.navigation.Routes
import com.smktech.livareo.ui.theme.LocalStatusColors
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.stateIn
import javax.inject.Inject

data class HomeUi(
    val loading: Boolean = true,
    val current: TourWithStops? = null,
    val today: List<TourWithStops> = emptyList(),
    val live: List<LiveStop> = emptyList(),
    val online: Boolean = true,
    val pendingSync: Int = 0,
    val driverName: String = "",
)

@HiltViewModel
class HomeViewModel @Inject constructor(private val repo: TourRepository, settings: SettingsRepository, connectivity: Connectivity) : ViewModel() {
    val ui: StateFlow<HomeUi> = combine(repo.observeCurrentTour(), repo.observeToday(), connectivity.online, repo.observePendingSync(), settings.settings) { cur, today, online, pending, s ->
        val focus = cur ?: today.firstOrNull { it.remaining > 0 } ?: today.firstOrNull()
        HomeUi(false, focus, today, focus?.let { repo.liveSchedule(it, System.currentTimeMillis(), s.alertFirstMin) }.orEmpty(), online, pending, s.driverName)
    }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), HomeUi())

    /** Modèles récurrents prévus aujourd'hui et pas encore utilisés : proposés en un geste, jamais créés à l'insu du livreur. */
    val dueTemplates: StateFlow<List<TourWithStops>> = combine(repo.observeTemplates(), repo.observeToday()) { templates, today ->
        val dow = java.time.LocalDate.now().dayOfWeek.value
        templates.filter { t ->
            val days = t.tour.recurrenceDays?.split(",")?.mapNotNull { it.trim().toIntOrNull() }.orEmpty()
            dow in days && today.none { it.tour.name == templateBaseName(t.tour.name) }
        }
    }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())

    fun createFromTemplate(t: TourWithStops, onCreated: (String) -> Unit) = viewModelScope.launch {
        onCreated(repo.duplicate(t.tour.id, asTemplate = false, date = java.time.LocalDate.now(), name = templateBaseName(t.tour.name)))
    }
}

fun templateBaseName(name: String) = name.removeSuffix(" (modèle)").trim()

/** Écran 3 : tableau de bord. */
@Composable
fun HomeScreen(nav: NavHostController, vm: HomeViewModel = hiltViewModel()) {
    val ui by vm.ui.collectAsStateWithLifecycle()
    val due by vm.dueTemplates.collectAsStateWithLifecycle()
    val status = LocalStatusColors.current
    Scaffold(topBar = { BrandTopBar("Livaréo") }) { pad ->
        LazyColumn(Modifier.fillMaxSize().padding(pad), contentPadding = PaddingValues(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            item {
                Text(
                    if (ui.driverName.isNotBlank()) tr("Bonjour ${ui.driverName}", "Hello ${ui.driverName}") else tr("Bonjour", "Hello"),
                    style = MaterialTheme.typography.headlineMedium,
                )
            }
            if (!ui.online) item { InfoBanner(tr("Hors connexion : vos tournées, statuts, OCR et scans restent disponibles. Les modifications seront synchronisées au retour du réseau.", "Offline: routes, statuses, OCR and scanning remain available."), kind = BannerKind.WARNING) }
            items(due, key = { "due-" + it.tour.id }) { t ->
                SectionCard(title = tr("Tournée récurrente du jour", "Today's recurring route")) {
                    Text(templateBaseName(t.tour.name) + tr(" · ${t.stops.size} arrêt(s) · ", " · ${t.stops.size} stop(s) · ") + recurrenceText(t.tour.recurrenceDays.orEmpty()))
                    Button(onClick = { vm.createFromTemplate(t) { id -> nav.navigate(Routes.TourDetail(id)) } }) { Text(tr("Créer la tournée d'aujourd'hui", "Create today's route")) }
                }
            }
            if (ui.pendingSync > 0) item { InfoBanner(tr("${ui.pendingSync} modification(s) en attente de synchronisation.", "${ui.pendingSync} change(s) waiting to sync.")) }
            if (ui.loading) {
                item { com.smktech.livareo.ui.components.SkeletonBlock(160.dp) }
                item { com.smktech.livareo.ui.components.SkeletonBlock(90.dp) }
            } else {
                val t = ui.current
                if (t == null) {
                    item {
                        EmptyState(Icons.Filled.Route, tr("Aucune tournée aujourd'hui", "No route today"),
                            tr("Créez une tournée puis ajoutez vos adresses à la main, à la voix, par photo ou par import.", "Create a route, then add stops manually, by voice, photo or import.")) {
                            BigActionButton(tr("Nouvelle tournée", "New route"), Icons.Filled.Add, { nav.navigate(Routes.TourEdit()) })
                        }
                    }
                } else {
                    item {
                        SectionCard(title = t.tour.name, onClick = { nav.navigate(Routes.TourDetail(t.tour.id)) }) {
                            Text("${t.tour.status.label} · ${(t.progress * 100).toInt()} %", color = MaterialTheme.colorScheme.onSurfaceVariant)
                            Spacer(Modifier.height(8.dp))
                            LinearProgressIndicator(progress = { t.progress }, modifier = Modifier.fillMaxWidth().height(8.dp), color = status.success)
                            Spacer(Modifier.height(12.dp))
                            Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                                StatTile(tr("Livraisons", "Deliveries"), t.total.toString(), Modifier.weight(1f))
                                StatTile(tr("Effectuées", "Done"), t.done.toString(), Modifier.weight(1f), accent = status.success)
                                StatTile(tr("Restantes", "Left"), t.remaining.toString(), Modifier.weight(1f))
                            }
                            Spacer(Modifier.height(10.dp))
                            val late = ui.live.count { it.risk == DeadlineRisk.LATE }
                            val atRisk = ui.live.count { it.risk == DeadlineRisk.AT_RISK }
                            Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                                StatTile(tr("Prioritaires", "Priority"), t.stops.count { it.priority != Priority.NORMAL && !it.status.isFinal }.toString(), Modifier.weight(1f))
                                StatTile(tr("Retards", "Late"), late.toString(), Modifier.weight(1f), accent = if (late > 0) status.danger else MaterialTheme.colorScheme.primary,
                                    hint = if (atRisk > 0) tr("$atRisk à risque", "$atRisk at risk") else null)
                                StatTile(tr("Échecs", "Failed"), t.failed.toString(), Modifier.weight(1f), accent = if (t.failed > 0) status.danger else MaterialTheme.colorScheme.primary)
                            }
                            Spacer(Modifier.height(10.dp))
                            Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                                StatTile(tr("Fin estimée", "Est. finish"), t.tour.plannedEndEpoch?.toLocalTimeText() ?: "—", Modifier.weight(1f),
                                    hint = tr("Estimation sans trafic", "No live traffic"))
                                StatTile(tr("Distance prévue", "Planned"), formatKm(t.tour.plannedDistanceM), Modifier.weight(1f),
                                    hint = if (t.tour.approximate) tr("Approximative", "Approximate") else null)
                                StatTile(tr("Parcourue", "Driven"), if (t.tour.measuredDistanceM > 0) formatKm(t.tour.measuredDistanceM) else "—", Modifier.weight(1f),
                                    hint = tr("Mesure GPS", "GPS measured"))
                            }
                        }
                    }
                    item {
                        BigActionButton(tr("Mode livreur", "Driver mode"), Icons.Filled.LocalShipping, { nav.navigate(Routes.Driver(t.tour.id)) }, Modifier.fillMaxWidth(), enabled = t.remaining > 0)
                    }
                }
                item {
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        AssistChip(onClick = { nav.navigate(Routes.TourEdit()) }, label = { Text(tr("Nouvelle tournée", "New route")) }, leadingIcon = { Icon(Icons.Filled.Add, null) })
                        AssistChip(onClick = { nav.navigate(Routes.Ocr(ui.current?.tour?.id)) }, label = { Text(tr("Scanner", "Scan")) }, leadingIcon = { Icon(Icons.Filled.DocumentScanner, null) })
                        AssistChip(onClick = { nav.navigate(Routes.Import(ui.current?.tour?.id)) }, label = { Text(tr("Importer", "Import")) }, leadingIcon = { Icon(Icons.Filled.UploadFile, null) })
                    }
                }
                if (ui.today.size > 1) {
                    item { Text(tr("Tournées du jour", "Today's routes"), style = MaterialTheme.typography.titleMedium) }
                    items(ui.today, key = { it.tour.id }) { tw ->
                        SectionCard(onClick = { nav.navigate(Routes.TourDetail(tw.tour.id)) }) {
                            Text(tw.tour.name, style = MaterialTheme.typography.titleSmall)
                            Text("${tw.done}/${tw.total} · ${tw.tour.status.label}", color = MaterialTheme.colorScheme.onSurfaceVariant)
                        }
                    }
                }
            }
        }
    }
}

@Composable
fun OfflineIcon() = Icon(Icons.Filled.CloudOff, null)
