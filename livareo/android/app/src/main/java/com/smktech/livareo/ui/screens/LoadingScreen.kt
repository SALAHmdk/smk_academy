package com.smktech.livareo.ui.screens

import android.content.Context
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Inventory2
import androidx.compose.material.icons.filled.QrCodeScanner
import androidx.compose.material3.Checkbox
import com.smktech.livareo.ui.components.ExtendedFloatingActionButton
import com.smktech.livareo.ui.components.FilterChip
import androidx.compose.material3.Icon
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.lifecycle.SavedStateHandle
import androidx.lifecycle.ViewModel
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewModelScope
import androidx.navigation.NavHostController
import com.smktech.livareo.data.db.ParcelEntity
import com.smktech.livareo.data.db.StopEntity
import com.smktech.livareo.data.repo.TourRepository
import com.smktech.livareo.domain.model.VehicleZone
import com.smktech.livareo.ui.components.EmptyState
import com.smktech.livareo.ui.components.InfoBanner
import com.smktech.livareo.ui.components.LivareoTopBar
import com.smktech.livareo.ui.components.SectionCard
import com.smktech.livareo.ui.components.tr
import com.smktech.livareo.ui.navigation.Routes
import com.smktech.livareo.ui.theme.LocalStatusColors
import dagger.hilt.android.lifecycle.HiltViewModel
import dagger.hilt.android.qualifiers.ApplicationContext
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch
import javax.inject.Inject

/** Groupe de chargement : une adresse (plusieurs livraisons possibles) dans l'ordre inverse de livraison. */
data class LoadGroup(val loadRank: Int, val deliveryRank: Int, val address: String, val stops: List<StopEntity>, val parcels: List<ParcelEntity>) {
    val parcelCount get() = stops.sumOf { it.parcelCount }
    val zone: VehicleZone get() = stops.map { it.vehicleZone }.firstOrNull { it != VehicleZone.NONE } ?: VehicleZone.NONE
}

data class LoadingUi(val groups: List<LoadGroup> = emptyList(), val checked: Set<String> = emptySet()) {
    fun isLoaded(g: LoadGroup) = if (g.parcels.isNotEmpty()) g.parcels.all { it.loaded } else g.stops.all { it.id in checked }
    val loadedCount get() = groups.count { isLoaded(it) }
}

@HiltViewModel
class LoadingViewModel @Inject constructor(
    savedState: SavedStateHandle,
    private val repo: TourRepository,
    @ApplicationContext context: Context,
) : ViewModel() {
    val tourId: String = savedState.get<String>("tourId")!!
    // Cases cochées à la main (arrêts sans code-barres), conservées localement par tournée.
    private val prefs = context.getSharedPreferences("loading_checklist", Context.MODE_PRIVATE)
    private val checked = MutableStateFlow(prefs.getStringSet(tourId, emptySet())!!.toSet())

    val ui = combine(repo.observeTour(tourId), repo.observeParcels(tourId), checked) { tw, parcels, ch ->
        if (tw == null) return@combine LoadingUi()
        val pending = tw.ordered.filter { !it.status.isFinal }
        val byStop = parcels.groupBy { it.stopId }
        // Regroupe les livraisons consécutives à la même adresse.
        val groups = mutableListOf<MutableList<StopEntity>>()
        pending.forEach { s ->
            val last = groups.lastOrNull()
            if (last != null && last.first().fullAddress.equals(s.fullAddress, ignoreCase = true)) last += s else groups += mutableListOf(s)
        }
        val n = groups.size
        LoadingUi(
            groups.mapIndexed { i, g -> LoadGroup(n - i, tw.ordered.indexOf(g.first()) + 1, g.first().fullAddress, g, g.flatMap { byStop[it.id].orEmpty() }) }.sortedBy { it.loadRank },
            ch,
        )
    }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), LoadingUi())

    fun toggle(g: LoadGroup) {
        if (g.parcels.isNotEmpty()) {
            val target = !g.parcels.all { it.loaded }
            viewModelScope.launch { g.parcels.forEach { repo.markParcelLoaded(it, target) } }
        } else {
            val ids = g.stops.map { it.id }
            val next = if (ids.all { it in checked.value }) checked.value - ids.toSet() else checked.value + ids
            checked.value = next
            prefs.edit().putStringSet(tourId, next).apply()
        }
    }
}

/** Écran 16 : assistant de chargement du véhicule. */
@Composable
fun LoadingScreen(tourId: String, nav: NavHostController, vm: LoadingViewModel = hiltViewModel()) {
    val ui by vm.ui.collectAsStateWithLifecycle()
    var byZone by remember { mutableStateOf(false) }
    val status = LocalStatusColors.current
    Scaffold(
        topBar = { LivareoTopBar(tr("Chargement", "Loading"), onBack = { nav.popBackStack() }) },
        floatingActionButton = {
            ExtendedFloatingActionButton(onClick = { nav.navigate(Routes.Barcode(tourId, "LOAD")) }, icon = { Icon(Icons.Filled.QrCodeScanner, null) }, text = { Text(tr("Scanner les colis", "Scan parcels")) })
        },
    ) { pad ->
        if (ui.groups.isEmpty()) {
            EmptyState(Icons.Filled.Inventory2, tr("Rien à charger", "Nothing to load"), tr("Ajoutez des livraisons à la tournée.", "Add deliveries to the route."), Modifier.padding(pad))
            return@Scaffold
        }
        LazyColumn(Modifier.fillMaxSize().padding(pad).padding(horizontal = 16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
            item {
                Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    InfoBanner(tr("Chargez dans l'ordre ci-dessous : le dernier arrêt de la tournée en premier (au fond), le premier arrêt en dernier (près de la porte).",
                        "Load in this order: last stop first (at the back), first stop last (near the door)."))
                    Text(tr("${ui.loadedCount} / ${ui.groups.size} adresses chargées", "${ui.loadedCount} / ${ui.groups.size} addresses loaded"), style = MaterialTheme.typography.labelLarge)
                    LinearProgressIndicator(progress = { ui.loadedCount / ui.groups.size.toFloat() }, modifier = Modifier.fillMaxWidth())
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        FilterChip(!byZone, { byZone = false }, label = { Text(tr("Ordre de chargement", "Loading order")) })
                        FilterChip(byZone, { byZone = true }, label = { Text(tr("Par zone du véhicule", "By vehicle zone")) })
                    }
                }
            }
            if (byZone) {
                ui.groups.groupBy { it.zone }.toSortedMap(compareBy { it.ordinal }).forEach { (zone, list) ->
                    item(key = "z-$zone") { Text(tr("Zone : ", "Zone: ") + zone.label + " (${list.sumOf { it.parcelCount }} colis)", style = MaterialTheme.typography.titleSmall, modifier = Modifier.padding(top = 8.dp)) }
                    items(list, key = { "zg-" + it.stops.first().id }) { g -> LoadRow(g, ui.isLoaded(g), status.success) { vm.toggle(g) } }
                }
            } else {
                items(ui.groups, key = { it.stops.first().id }) { g -> LoadRow(g, ui.isLoaded(g), status.success) { vm.toggle(g) } }
            }
            item { Text(" ", Modifier.padding(bottom = 72.dp)) }
        }
    }
}

@Composable
private fun LoadRow(g: LoadGroup, loaded: Boolean, okColor: androidx.compose.ui.graphics.Color, onToggle: () -> Unit) {
    SectionCard(Modifier.clickable(onClick = onToggle)) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Checkbox(loaded, { onToggle() })
            Column(Modifier.weight(1f)) {
                Text("${g.loadRank}. " + g.address, style = MaterialTheme.typography.titleSmall)
                Text(
                    tr("Livraison n°${g.deliveryRank}", "Delivery #${g.deliveryRank}") + " · ${g.parcelCount} colis" +
                        (if (g.stops.size > 1) tr(" · ${g.stops.size} livraisons à cette adresse", " · ${g.stops.size} deliveries here") else "") +
                        " · " + g.zone.label,
                    style = MaterialTheme.typography.bodySmall,
                )
                if (g.parcels.isNotEmpty()) Text(
                    tr("Codes : ", "Codes: ") + g.parcels.joinToString { it.barcode + if (it.loaded) " ✓" else "" },
                    style = MaterialTheme.typography.labelSmall,
                )
            }
            if (loaded) Text(tr("Chargé", "Loaded"), color = okColor, style = MaterialTheme.typography.labelLarge)
        }
    }
}
