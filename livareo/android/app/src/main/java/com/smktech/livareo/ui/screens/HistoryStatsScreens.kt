package com.smktech.livareo.ui.screens

import androidx.compose.foundation.Canvas
import androidx.compose.foundation.gestures.detectTapGestures
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.History
import androidx.compose.material.icons.filled.Insights
import com.smktech.livareo.ui.components.FilterChip
import androidx.compose.material3.IconButton
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Tab
import androidx.compose.material3.TabRow
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.lifecycle.ViewModel
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewModelScope
import androidx.navigation.NavHostController
import com.smktech.livareo.data.db.TourWithStops
import com.smktech.livareo.data.db.toLocalTimeText
import com.smktech.livareo.data.files.formatDate
import com.smktech.livareo.data.repo.TourRepository
import com.smktech.livareo.domain.model.StopStatus
import com.smktech.livareo.ui.components.BrandTopBar
import com.smktech.livareo.ui.components.EmptyState
import com.smktech.livareo.ui.components.InfoBanner
import com.smktech.livareo.ui.components.LivareoTopBar
import com.smktech.livareo.ui.components.SectionCard
import com.smktech.livareo.ui.components.StatTile
import com.smktech.livareo.ui.components.formatKm
import com.smktech.livareo.ui.components.tr
import com.smktech.livareo.ui.navigation.Routes
import com.smktech.livareo.ui.theme.LocalStatusColors
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import java.time.DayOfWeek
import java.time.LocalDate
import java.time.ZoneId
import java.time.format.DateTimeFormatter
import java.time.temporal.TemporalAdjusters
import java.util.Locale
import javax.inject.Inject

// ============================================================ Écran 17 : historique

@HiltViewModel
class HistoryViewModel @Inject constructor(repo: TourRepository) : ViewModel() {
    val tours = combine(repo.observeActiveTours(), repo.observeArchived()) { a, b -> (a + b).sortedWith(compareByDescending<TourWithStops> { it.tour.dateEpochDay }.thenByDescending { it.tour.startTimeMin }) }
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), null)
    val events = repo.observeRecentEvents().stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())
}

@Composable
fun HistoryScreen(nav: NavHostController, vm: HistoryViewModel = hiltViewModel()) {
    val tours by vm.tours.collectAsStateWithLifecycle()
    val events by vm.events.collectAsStateWithLifecycle()
    var tab by remember { mutableIntStateOf(0) }
    Scaffold(topBar = { LivareoTopBar(tr("Historique", "History"), onBack = { nav.popBackStack() }) }) { pad ->
        Column(Modifier.fillMaxSize().padding(pad)) {
            com.smktech.livareo.ui.components.SegmentedControl(
                listOf(tr("Tournées", "Routes"), tr("Événements", "Events")), tab, { tab = it },
                Modifier.padding(horizontal = 16.dp, vertical = 8.dp),
            )
            val list = tours
            if (tab == 0) {
                if (list != null && list.isEmpty()) EmptyState(Icons.Filled.History, tr("Aucune tournée", "No route yet"), tr("Vos tournées passées apparaîtront ici.", "Past routes will appear here."))
                LazyColumn(Modifier.fillMaxSize().padding(horizontal = 16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    items(list.orEmpty(), key = { it.tour.id }) { tw ->
                        SectionCard(onClick = { nav.navigate(Routes.TourDetail(tw.tour.id)) }) {
                            Text(tw.tour.name, style = MaterialTheme.typography.titleMedium)
                            Text(formatDate(tw.tour.date) + " · " + tw.tour.status.label + if (tw.tour.archived) tr(" · archivée", " · archived") else "", style = MaterialTheme.typography.bodySmall)
                            Text(
                                tr("${tw.done} livrées · ${tw.failed} échecs · ${tw.total} arrêts", "${tw.done} delivered · ${tw.failed} failed · ${tw.total} stops") +
                                    (if (tw.tour.measuredDistanceM > 0) " · " + formatKm(tw.tour.measuredDistanceM) + tr(" mesurés", " measured") else "") +
                                    (tw.tour.plannedDistanceM?.let { " · " + formatKm(it) + tr(" prévus", " planned") } ?: ""),
                                style = MaterialTheme.typography.labelMedium,
                            )
                        }
                    }
                }
            } else {
                val names = list.orEmpty().flatMap { it.stops }.associate { it.id to it.title }
                LazyColumn(Modifier.fillMaxSize().padding(horizontal = 16.dp)) {
                    items(events, key = { it.id }) { e ->
                        val what = when (e.type) {
                            "STATUS" -> (StopStatus.entries.find { it.name == e.toValue }?.label ?: e.toValue.orEmpty())
                            "CREATED" -> tr("Ajoutée", "Added"); "EDITED" -> tr("Modifiée", "Edited"); "PROOF" -> tr("Preuve", "Proof")
                            "RETRY" -> tr("Nouvelle tentative", "Retry"); else -> e.type
                        }
                        Column(Modifier.padding(vertical = 6.dp)) {
                            Text("${java.time.Instant.ofEpochMilli(e.timestamp).atZone(ZoneId.systemDefault()).toLocalDate().let { formatDate(it) }} ${e.timestamp.toLocalTimeText()} — $what", style = MaterialTheme.typography.labelMedium)
                            Text(names[e.stopId] ?: tr("(livraison supprimée)", "(deleted delivery)"), style = MaterialTheme.typography.bodySmall)
                            e.note?.let { Text(it, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant) }
                        }
                    }
                }
            }
        }
    }
}

// ============================================================ Écran 18 : statistiques

enum class StatPeriod(val fr: String, val en: String) { DAY("Jours", "Days"), WEEK("Semaines", "Weeks"), MONTH("Mois", "Months") }

/** Mesure affichée. `estimated` = valeur calculée par la planification, pas mesurée sur le terrain. */
enum class StatMetric(val fr: String, val en: String, val estimated: Boolean, val unit: String) {
    DELIVERED("Livraisons réussies", "Successful deliveries", false, ""),
    FAILED("Échecs", "Failures", false, ""),
    MEASURED_KM("Km mesurés (GPS)", "Measured km (GPS)", false, " km"),
    PLANNED_KM("Km planifiés", "Planned km", true, " km"),
    SAVED_KM("Km économisés", "Km saved", true, " km"),
}

data class StatBucket(
    val label: String, val from: LocalDate,
    val delivered: Int = 0, val failed: Int = 0, val total: Int = 0,
    val onTime: Int = 0, val withDeadline: Int = 0,
    val measuredKm: Double = 0.0, val plannedKm: Double = 0.0, val savedKm: Double = 0.0, val tours: Int = 0,
) {
    fun value(m: StatMetric): Double = when (m) {
        StatMetric.DELIVERED -> delivered.toDouble(); StatMetric.FAILED -> failed.toDouble()
        StatMetric.MEASURED_KM -> measuredKm; StatMetric.PLANNED_KM -> plannedKm; StatMetric.SAVED_KM -> savedKm
    }
}

object StatsCalculator {
    private val dayFmt get() = DateTimeFormatter.ofPattern("EEE d", Locale.getDefault())
    private val monthFmt get() = DateTimeFormatter.ofPattern("MMM", Locale.getDefault())

    fun range(period: StatPeriod, today: LocalDate): List<LocalDate> = when (period) {
        StatPeriod.DAY -> (6 downTo 0).map { today.minusDays(it.toLong()) }
        StatPeriod.WEEK -> { val monday = today.with(TemporalAdjusters.previousOrSame(DayOfWeek.MONDAY)); (7 downTo 0).map { monday.minusWeeks(it.toLong()) } }
        StatPeriod.MONTH -> (5 downTo 0).map { today.withDayOfMonth(1).minusMonths(it.toLong()) }
    }

    fun next(period: StatPeriod, d: LocalDate): LocalDate = when (period) { StatPeriod.DAY -> d.plusDays(1); StatPeriod.WEEK -> d.plusWeeks(1); StatPeriod.MONTH -> d.plusMonths(1) }

    fun compute(period: StatPeriod, tours: List<TourWithStops>, today: LocalDate = LocalDate.now()): List<StatBucket> {
        val starts = range(period, today)
        return starts.map { from ->
            val to = next(period, from)
            val inBucket = tours.filter { !it.tour.isTemplate && it.tour.date >= from && it.tour.date < to }
            var onTime = 0; var withDeadline = 0
            inBucket.forEach { tw ->
                val dayStart = tw.tour.date.atStartOfDay(ZoneId.systemDefault()).toInstant().toEpochMilli()
                tw.stops.filter { it.status == StopStatus.DELIVERED }.forEach { s ->
                    val end = s.window.effectiveEnd ?: return@forEach
                    withDeadline++
                    if (s.completedAt != null && s.completedAt <= dayStart + end * 60_000L) onTime++
                }
            }
            StatBucket(
                label = when (period) { StatPeriod.DAY -> from.format(dayFmt); StatPeriod.WEEK -> "S" + from.get(java.time.temporal.IsoFields.WEEK_OF_WEEK_BASED_YEAR); StatPeriod.MONTH -> from.format(monthFmt) },
                from = from,
                delivered = inBucket.sumOf { tw -> tw.stops.count { it.status == StopStatus.DELIVERED } },
                failed = inBucket.sumOf { it.failed },
                total = inBucket.sumOf { it.total },
                onTime = onTime, withDeadline = withDeadline,
                measuredKm = inBucket.sumOf { it.tour.measuredDistanceM } / 1000.0,
                plannedKm = inBucket.sumOf { (it.tour.plannedDistanceM ?: 0).toDouble() } / 1000.0,
                savedKm = inBucket.sumOf { t -> val i = t.tour.initialDistanceM; val p = t.tour.plannedDistanceM; if (i != null && p != null && i > p) (i - p).toDouble() else 0.0 } / 1000.0,
                tours = inBucket.size,
            )
        }
    }
}

@HiltViewModel
class StatsViewModel @Inject constructor(private val repo: TourRepository) : ViewModel() {
    private val _buckets = MutableStateFlow<List<StatBucket>?>(null)
    val buckets = _buckets.asStateFlow()
    fun load(period: StatPeriod) = viewModelScope.launch {
        _buckets.value = null
        val today = LocalDate.now()
        val from = StatsCalculator.range(period, today).first()
        val tours = repo.toursBetween(from, today.plusDays(1))
        _buckets.value = withContext(Dispatchers.Default) { StatsCalculator.compute(period, tours, today) }
    }
}

@Composable
fun StatsScreen(nav: NavHostController, vm: StatsViewModel = hiltViewModel()) {
    var period by remember { mutableStateOf(StatPeriod.DAY) }
    var metric by remember { mutableStateOf(StatMetric.DELIVERED) }
    val buckets by vm.buckets.collectAsStateWithLifecycle()
    LaunchedEffect(period) { vm.load(period) }
    val status = LocalStatusColors.current
    Scaffold(topBar = {
        BrandTopBar(tr("Statistiques", "Statistics")) {
            IconButton(onClick = { nav.navigate(Routes.History) }) { Icon(Icons.Filled.History, tr("Historique", "History")) }
        }
    }) { pad ->
        Column(Modifier.fillMaxSize().padding(pad).verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                StatPeriod.entries.forEach { p -> FilterChip(period == p, { period = p }, label = { Text(tr(p.fr, p.en)) }) }
            }
            val b = buckets
            if (b == null) { com.smktech.livareo.ui.components.SkeletonBlock(220.dp); return@Column }
            if (b.all { it.tours == 0 }) {
                EmptyState(Icons.Filled.Insights, tr("Pas encore de données", "No data yet"), tr("Les statistiques se remplissent au fil de vos tournées. Aucune donnée n'est inventée.", "Stats fill in as you complete routes. No data is invented."))
                return@Column
            }
            val delivered = b.sumOf { it.delivered }; val total = b.sumOf { it.total }; val failed = b.sumOf { it.failed }
            val withDl = b.sumOf { it.withDeadline }; val onTime = b.sumOf { it.onTime }
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                StatTile(tr("Livrées", "Delivered"), "$delivered", Modifier.weight(1f), accent = status.success, hint = tr("sur $total arrêts", "of $total stops"))
                StatTile(tr("Échecs", "Failures"), "$failed", Modifier.weight(1f), accent = status.danger)
            }
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                StatTile(tr("Réussite", "Success rate"), if (total > 0) "${delivered * 100 / total} %" else "—", Modifier.weight(1f))
                StatTile(tr("À l'heure", "On time"), if (withDl > 0) "${onTime * 100 / withDl} %" else "—", Modifier.weight(1f), hint = tr("livraisons avec heure limite", "deliveries with deadline"))
            }
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                StatTile(tr("Km mesurés", "Measured km"), "%.1f".format(b.sumOf { it.measuredKm }), Modifier.weight(1f), hint = tr("réel (GPS)", "real (GPS)"))
                StatTile(tr("Km économisés", "Km saved"), "%.1f".format(b.sumOf { it.savedKm }), Modifier.weight(1f), hint = tr("estimé vs ordre de saisie", "estimated vs entry order"))
            }
            SectionCard(title = tr("Évolution", "Trend")) {
                FlowRow(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                    StatMetric.entries.forEach { m -> FilterChip(metric == m, { metric = m }, label = { Text(tr(m.fr, m.en) + if (m.estimated) tr(" (estimé)", " (est.)") else "") }) }
                }
                BarChart(b.map { it.label }, b.map { it.value(metric) }, metric.unit, metric.estimated)
                Text(
                    if (metric.estimated) tr("Valeur estimée par la planification (temps de trajet calculés, sans trafic).", "Estimated by planning (computed travel times, no traffic).")
                    else tr("Valeur réelle enregistrée pendant les tournées.", "Real value recorded during routes."),
                    style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant,
                )
                // Vue tableau : valeurs exactes, accessible sans le graphique.
                b.forEach { x ->
                    Row(Modifier.fillMaxWidth()) {
                        Text(x.label, Modifier.weight(1f), style = MaterialTheme.typography.bodySmall)
                        Text(fmtVal(x.value(metric), metric.unit), style = MaterialTheme.typography.bodySmall)
                    }
                }
            }
            InfoBanner(tr("Les kilomètres mesurés ne comptent que les trajets effectués avec le mode livreur ouvert.", "Measured km only include driving with driver mode open."))
        }
    }
}

private fun fmtVal(v: Double, unit: String) = if (unit.isEmpty()) "%.0f".format(v) else "%.1f%s".format(v, unit)

/** Histogramme à une série : barres fines arrondies, grille discrète, valeur affichée au toucher. */
@Composable
fun BarChart(labels: List<String>, values: List<Double>, unit: String, estimated: Boolean) {
    var selected by remember(values) { mutableStateOf<Int?>(null) }
    val bar = MaterialTheme.colorScheme.primary
    val grid = MaterialTheme.colorScheme.outlineVariant
    val max = (values.maxOrNull() ?: 0.0).coerceAtLeast(1.0)
    val desc = labels.zip(values).joinToString { (l, v) -> "$l ${fmtVal(v, unit)}" }
    Column {
        Text(selected?.let { "${labels[it]} : ${fmtVal(values[it], unit)}" } ?: tr("Touchez une barre pour voir la valeur", "Tap a bar to see its value"),
            style = MaterialTheme.typography.labelLarge, modifier = Modifier.padding(vertical = 4.dp))
        Canvas(
            Modifier.fillMaxWidth().height(170.dp).semantics { contentDescription = desc }
                .pointerInput(values) {
                    detectTapGestures { o -> val slot = size.width / values.size.coerceAtLeast(1); selected = (o.x / slot).toInt().coerceIn(0, values.lastIndex) }
                },
        ) {
            val n = values.size.coerceAtLeast(1)
            val slot = size.width / n
            val w = (slot * 0.5f).coerceAtMost(28.dp.toPx())
            listOf(0.5f, 1f).forEach { f -> drawLine(grid, Offset(0f, size.height * (1 - f)), Offset(size.width, size.height * (1 - f)), strokeWidth = 1f) }
            drawLine(grid, Offset(0f, size.height), Offset(size.width, size.height), strokeWidth = 2f)
            values.forEachIndexed { i, v ->
                val h = (v / max * (size.height - 4.dp.toPx())).toFloat()
                if (h <= 0f) return@forEachIndexed
                val x = slot * i + (slot - w) / 2
                val alpha = if (selected == null || selected == i) 1f else 0.45f
                val r = 4.dp.toPx().coerceAtMost(h / 2)
                // Coins arrondis en haut uniquement, base posée sur l'axe.
                val path = Path().apply {
                    moveTo(x, size.height); lineTo(x, size.height - h + r)
                    quadraticTo(x, size.height - h, x + r, size.height - h); lineTo(x + w - r, size.height - h)
                    quadraticTo(x + w, size.height - h, x + w, size.height - h + r); lineTo(x + w, size.height); close()
                }
                if (estimated) drawPath(path, bar.copy(alpha = alpha), style = Stroke(2.dp.toPx())) else drawPath(path, bar.copy(alpha = alpha))
            }
        }
        Row(Modifier.fillMaxWidth()) {
            labels.forEach { Text(it, Modifier.weight(1f), style = MaterialTheme.typography.labelSmall, textAlign = TextAlign.Center, maxLines = 1) }
        }
    }
}

