package com.smktech.livareo.ui.screens

import kotlinx.coroutines.launch
import com.smktech.livareo.ui.components.Button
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
import androidx.compose.material.icons.automirrored.filled.KeyboardArrowRight
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.ui.draw.clip
import androidx.compose.ui.Alignment
import com.smktech.livareo.ui.components.KeyValueRow
import com.smktech.livareo.ui.components.Metric
import com.smktech.livareo.ui.components.QuickAction
import com.smktech.livareo.ui.components.RowSeparator
import androidx.compose.material.icons.filled.Add
import androidx.compose.material.icons.filled.CloudOff
import androidx.compose.material.icons.filled.DocumentScanner
import androidx.compose.material.icons.filled.LocalShipping
import androidx.compose.material.icons.filled.Route
import androidx.compose.material.icons.filled.UploadFile
import com.smktech.livareo.ui.components.AssistChip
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
import kotlinx.coroutines.flow.map
import kotlinx.coroutines.launch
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
class HomeViewModel @Inject constructor(private val repo: TourRepository, private val settings: SettingsRepository, connectivity: Connectivity) : ViewModel() {
    /** Carte « Nouveautés » : affichée une fois après une mise à jour (pas après une première installation). */
    val whatsNew: StateFlow<Boolean> = settings.settings.map { it.onboardingDone && it.lastSeenVersionCode < com.smktech.livareo.BuildConfig.VERSION_CODE }
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), false)

    fun dismissWhatsNew() = viewModelScope.launch { settings.update { it.copy(lastSeenVersionCode = com.smktech.livareo.BuildConfig.VERSION_CODE) } }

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
    val whatsNew by vm.whatsNew.collectAsStateWithLifecycle()
    val status = LocalStatusColors.current
    Scaffold(topBar = { BrandTopBar(tr("Aujourd'hui", "Today")) }) { pad ->
        LazyColumn(Modifier.fillMaxSize().padding(pad), contentPadding = PaddingValues(16.dp, 0.dp, 16.dp, 16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            item {
                val date = java.time.LocalDate.now().format(java.time.format.DateTimeFormatter.ofPattern("EEEE d MMMM", java.util.Locale.getDefault()))
                    .replaceFirstChar { it.titlecase(java.util.Locale.getDefault()) }
                Text(
                    date + (if (ui.driverName.isNotBlank()) tr(" · Bonjour ${ui.driverName}", " · Hello ${ui.driverName}") else ""),
                    style = MaterialTheme.typography.bodyLarge, color = MaterialTheme.colorScheme.onSurfaceVariant,
                    modifier = Modifier.padding(start = 4.dp),
                )
            }
            if (whatsNew) item {
                SectionCard(title = tr("Nouveautés de la version ${com.smktech.livareo.BuildConfig.VERSION_NAME}", "What's new in ${com.smktech.livareo.BuildConfig.VERSION_NAME}")) {
                    Text(
                        tr("• Recherche comme Google Maps : commerces, entreprises et enseignes, avec la distance (clé Google à ajouter dans Réglages > Recherche de lieux Google Maps).\n• Vue satellite et hybride sur la carte (bouton « couches » en haut à droite) : photographies aériennes IGN très détaillées, idéales pour repérer une entrée ou un quai.\n• Recherche d'adresse plus fiable : IGN, géocodeur du téléphone (Google), OpenStreetMap et lieux nommés, avec nettoyage automatique (étage, bâtiment, CEDEX…).\n• Nouveau design inspiré d'iOS : grands titres, listes groupées, barre d'onglets flottante.\n• Vos tournées, réglages et historique ont été conservés.",
                            "• Google Maps-like place search (add a Google key in Settings).\n• Satellite and hybrid map views (layers button, top right).\n• More reliable address search: IGN, the phone's geocoder (Google), OpenStreetMap and named places, with automatic clean-up.\n• New iOS-inspired design.\n• Your routes, settings and history were kept."),
                        style = MaterialTheme.typography.bodyMedium,
                    )
                    Spacer(Modifier.height(10.dp))
                    com.smktech.livareo.ui.components.OutlinedButton(onClick = { vm.dismissWhatsNew() }) { Text(tr("J'ai compris", "Got it")) }
                }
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
                        val late = ui.live.count { it.risk == DeadlineRisk.LATE }
                        val atRisk = ui.live.count { it.risk == DeadlineRisk.AT_RISK }
                        SectionCard(onClick = { nav.navigate(Routes.TourDetail(t.tour.id)) }) {
                            Row(verticalAlignment = Alignment.CenterVertically) {
                                Column(Modifier.weight(1f)) {
                                    Text(t.tour.name, style = MaterialTheme.typography.titleLarge, maxLines = 2)
                                    Text("${t.tour.status.label} · ${(t.progress * 100).toInt()} %", style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onSurfaceVariant)
                                }
                                Icon(Icons.AutoMirrored.Filled.KeyboardArrowRight, null, tint = com.smktech.livareo.ui.theme.LocalAppleColors.current.tertiaryLabel)
                            }
                            Spacer(Modifier.height(14.dp))
                            LinearProgressIndicator(
                                progress = { t.progress }, modifier = Modifier.fillMaxWidth().height(6.dp).clip(RoundedCornerShape(50)),
                                color = status.success, trackColor = com.smktech.livareo.ui.theme.LocalAppleColors.current.fill, drawStopIndicator = {}, gapSize = 0.dp,
                            )
                            Spacer(Modifier.height(16.dp))
                            Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                                Metric(tr("Restantes", "Left"), t.remaining.toString(), Modifier.weight(1f), color = MaterialTheme.colorScheme.primary)
                                Metric(tr("Livrées", "Done"), t.done.toString(), Modifier.weight(1f), color = status.success)
                                Metric(tr("Retards", "Late"), late.toString(), Modifier.weight(1f), color = if (late > 0) status.danger else MaterialTheme.colorScheme.onSurface,
                                    hint = if (atRisk > 0) tr("$atRisk à risque", "$atRisk at risk") else null)
                                Metric(tr("Échecs", "Failed"), t.failed.toString(), Modifier.weight(1f), color = if (t.failed > 0) status.danger else MaterialTheme.colorScheme.onSurface)
                            }
                            Spacer(Modifier.height(10.dp))
                            RowSeparator()
                            KeyValueRow(tr("Livraisons", "Deliveries"), t.total.toString())
                            RowSeparator()
                            KeyValueRow(tr("Prioritaires", "Priority"), t.stops.count { it.priority != Priority.NORMAL && !it.status.isFinal }.toString())
                            RowSeparator()
                            KeyValueRow(tr("Fin estimée", "Est. finish"), t.tour.plannedEndEpoch?.toLocalTimeText() ?: "—", note = tr("Estimation sans trafic", "No live traffic"))
                            RowSeparator()
                            KeyValueRow(tr("Distance prévue", "Planned"), formatKm(t.tour.plannedDistanceM), note = if (t.tour.approximate) tr("Approximative (vol d'oiseau)", "Approximate") else null)
                            RowSeparator()
                            KeyValueRow(tr("Parcourue", "Driven"), if (t.tour.measuredDistanceM > 0) formatKm(t.tour.measuredDistanceM) else "—", note = tr("Mesure GPS", "GPS measured"))
                        }
                    }
                    item {
                        BigActionButton(tr("Mode livreur", "Driver mode"), Icons.Filled.LocalShipping, { nav.navigate(Routes.Driver(t.tour.id)) }, Modifier.fillMaxWidth(), enabled = t.remaining > 0)
                    }
                }
                item {
                    Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                        QuickAction(Icons.Filled.Add, tr("Nouvelle tournée", "New route"), { nav.navigate(Routes.TourEdit()) }, Modifier.weight(1f))
                        QuickAction(Icons.Filled.DocumentScanner, tr("Scanner", "Scan"), { nav.navigate(Routes.Ocr(ui.current?.tour?.id)) }, Modifier.weight(1f))
                        QuickAction(Icons.Filled.UploadFile, tr("Importer", "Import"), { nav.navigate(Routes.Import(ui.current?.tour?.id)) }, Modifier.weight(1f))
                    }
                }
                if (ui.today.size > 1) {
                    item { Text(tr("Tournées du jour", "Today's routes"), style = MaterialTheme.typography.titleSmall, modifier = Modifier.padding(start = 4.dp, top = 6.dp)) }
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
