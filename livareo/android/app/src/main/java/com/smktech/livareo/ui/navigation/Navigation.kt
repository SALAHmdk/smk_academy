package com.smktech.livareo.ui.navigation

import android.net.Uri
import androidx.compose.foundation.layout.padding
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.BarChart
import androidx.compose.material.icons.filled.DocumentScanner
import androidx.compose.material.icons.filled.Home
import androidx.compose.material.icons.filled.Person
import androidx.compose.material.icons.filled.Route
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.navigation.NavDestination.Companion.hasRoute
import androidx.navigation.NavDestination.Companion.hierarchy
import androidx.navigation.NavGraph.Companion.findStartDestination
import androidx.navigation.NavHostController
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.currentBackStackEntryAsState
import androidx.navigation.compose.rememberNavController
import androidx.navigation.toRoute
import com.smktech.livareo.ui.components.tr
import com.smktech.livareo.ui.screens.AboutScreen
import com.smktech.livareo.ui.screens.BarcodeScreen
import com.smktech.livareo.ui.screens.DriverScreen
import com.smktech.livareo.ui.screens.HistoryScreen
import com.smktech.livareo.ui.screens.HomeScreen
import com.smktech.livareo.ui.screens.ImportScreen
import com.smktech.livareo.ui.screens.LoadingScreen
import com.smktech.livareo.ui.screens.MapScreen
import com.smktech.livareo.ui.screens.PickPointScreen
import com.smktech.livareo.ui.screens.OcrScreen
import com.smktech.livareo.ui.screens.OptimizationScreen
import com.smktech.livareo.ui.screens.PrivacyScreen
import com.smktech.livareo.ui.screens.ProfileScreen
import com.smktech.livareo.ui.screens.ProofScreen
import com.smktech.livareo.ui.screens.ScannerHubScreen
import com.smktech.livareo.ui.screens.SettingsScreen
import com.smktech.livareo.ui.screens.StatsScreen
import com.smktech.livareo.ui.screens.StopDetailScreen
import com.smktech.livareo.ui.screens.StopEditScreen
import com.smktech.livareo.ui.screens.TourDetailScreen
import com.smktech.livareo.ui.screens.TourEditScreen
import com.smktech.livareo.ui.screens.ToursScreen
import com.smktech.livareo.ui.screens.VoiceScreen
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.serialization.Serializable
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.selection.selectable
import androidx.compose.foundation.selection.selectableGroup
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.ui.Alignment
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.smktech.livareo.ui.theme.LocalAppleColors

object Routes {
    @Serializable data object Home
    @Serializable data object Tours
    @Serializable data object Scanner
    @Serializable data object Stats
    @Serializable data object Profile
    @Serializable data class TourEdit(val tourId: String? = null, val fromTemplate: String? = null)
    @Serializable data class TourDetail(val tourId: String)
    @Serializable data class StopEdit(val tourId: String, val stopId: String? = null)
    @Serializable data class Voice(val tourId: String)
    @Serializable data class Ocr(val tourId: String? = null)
    @Serializable data class Barcode(val tourId: String? = null, val mode: String = "FIND", val stopId: String? = null)
    @Serializable data class Import(val tourId: String? = null, val shared: Boolean = false)
    @Serializable data class TourMap(val tourId: String)
    /** Placement manuel d'un point ; résultat renvoyé à l'écran précédent sous la clé « picked_<mode> ». */
    @Serializable data class PickPoint(val lat: Double? = null, val lng: Double? = null, val mode: String = "POSITION")
    @Serializable data class Optimize(val tourId: String)
    @Serializable data class Driver(val tourId: String)
    @Serializable data class StopDetail(val stopId: String)
    @Serializable data class Proof(val stopId: String)
    @Serializable data class Loading(val tourId: String)
    @Serializable data object History
    @Serializable data object Settings
    @Serializable data object About
    @Serializable data object Privacy
}

/** Documents reçus via le menu Partager d'une autre application. */
object ShareInbox {
    val uris = MutableStateFlow<List<Uri>>(emptyList())
    val text = MutableStateFlow<String?>(null)
}

private data class Tab(val route: Any, val icon: ImageVector, val fr: String, val en: String)

private val tabs = listOf(
    Tab(Routes.Home, Icons.Filled.Home, "Accueil", "Home"),
    Tab(Routes.Tours, Icons.Filled.Route, "Tournées", "Routes"),
    Tab(Routes.Scanner, Icons.Filled.DocumentScanner, "Scanner", "Scan"),
    Tab(Routes.Stats, Icons.Filled.BarChart, "Statistiques", "Stats"),
    Tab(Routes.Profile, Icons.Filled.Person, "Profil", "Profile"),
)

@Composable
fun LivareoNavHost(nav: NavHostController = rememberNavController()) {
    val entry by nav.currentBackStackEntryAsState()
    val dest = entry?.destination
    val showBar = tabs.any { t -> dest?.hierarchy?.any { it.hasRoute(t.route::class) } == true }
    val sharedUris by ShareInbox.uris.collectAsState()
    val sharedText by ShareInbox.text.collectAsState()
    LaunchedEffect(sharedUris, sharedText) {
        if (sharedUris.isNotEmpty() || sharedText != null) nav.navigate(Routes.Import(shared = true))
    }
    Box(Modifier.fillMaxSize().background(MaterialTheme.colorScheme.background)) {
        NavHost(nav, startDestination = Routes.Home, modifier = Modifier.fillMaxSize().padding(bottom = if (showBar) FloatingTabBarInset else 0.dp)) {
            composable<Routes.Home> { HomeScreen(nav) }
            composable<Routes.Tours> { ToursScreen(nav) }
            composable<Routes.Scanner> { ScannerHubScreen(nav) }
            composable<Routes.Stats> { StatsScreen(nav) }
            composable<Routes.Profile> { ProfileScreen(nav) }
            composable<Routes.TourEdit> { val r = it.toRoute<Routes.TourEdit>(); TourEditScreen(r.tourId, r.fromTemplate, nav) }
            composable<Routes.TourDetail> { TourDetailScreen(it.toRoute<Routes.TourDetail>().tourId, nav) }
            composable<Routes.StopEdit> { val r = it.toRoute<Routes.StopEdit>(); StopEditScreen(r.tourId, r.stopId, nav) }
            composable<Routes.Voice> { VoiceScreen(it.toRoute<Routes.Voice>().tourId, nav) }
            composable<Routes.Ocr> { OcrScreen(it.toRoute<Routes.Ocr>().tourId, nav) }
            composable<Routes.Barcode> { val r = it.toRoute<Routes.Barcode>(); BarcodeScreen(r.tourId, r.mode, r.stopId, nav) }
            composable<Routes.Import> { val r = it.toRoute<Routes.Import>(); ImportScreen(r.tourId, r.shared, nav) }
            composable<Routes.TourMap> { MapScreen(it.toRoute<Routes.TourMap>().tourId, nav) }
            composable<Routes.PickPoint> { val r = it.toRoute<Routes.PickPoint>(); PickPointScreen(r.lat, r.lng, r.mode, nav) }
            composable<Routes.Optimize> { OptimizationScreen(it.toRoute<Routes.Optimize>().tourId, nav) }
            composable<Routes.Driver> { DriverScreen(it.toRoute<Routes.Driver>().tourId, nav) }
            composable<Routes.StopDetail> { StopDetailScreen(it.toRoute<Routes.StopDetail>().stopId, nav) }
            composable<Routes.Proof> { ProofScreen(it.toRoute<Routes.Proof>().stopId, nav) }
            composable<Routes.Loading> { LoadingScreen(it.toRoute<Routes.Loading>().tourId, nav) }
            composable<Routes.History> { HistoryScreen(nav) }
            composable<Routes.Settings> { SettingsScreen(nav) }
            composable<Routes.About> { AboutScreen(nav) }
            composable<Routes.Privacy> { PrivacyScreen(nav) }
        }
        if (showBar) FloatingTabBar(
            selected = tabs.indexOfFirst { t -> dest?.hierarchy?.any { it.hasRoute(t.route::class) } == true },
            onSelect = { t ->
                nav.navigate(t.route) {
                    popUpTo(nav.graph.findStartDestination().id) { saveState = true }
                    launchSingleTop = true
                    restoreState = true
                }
            },
            modifier = Modifier.align(Alignment.BottomCenter),
        )
    }
}

/** Hauteur réservée sous le contenu pour la barre d'onglets flottante (hors barre système). */
private val FloatingTabBarInset = 84.dp

/**
 * Barre d'onglets façon iOS (Liquid Glass) : îlot en forme de gélule qui flotte au-dessus du
 * contenu, matériau translucide, symboles pleins teintés pour l'onglet actif, gris sinon.
 */
@Composable
private fun FloatingTabBar(selected: Int, onSelect: (Tab) -> Unit, modifier: Modifier = Modifier) {
    val apple = LocalAppleColors.current
    Box(modifier.fillMaxWidth().navigationBarsPadding().padding(horizontal = 16.dp, vertical = 8.dp)) {
        Row(
            Modifier.fillMaxWidth().height(64.dp)
                .shadow(18.dp, CircleShape, ambientColor = Color.Black.copy(alpha = 0.10f), spotColor = Color.Black.copy(alpha = 0.16f))
                .clip(CircleShape).background(apple.glass).border(0.5.dp, apple.glassBorder, CircleShape)
                .selectableGroup().padding(horizontal = 6.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            tabs.forEachIndexed { i, t ->
                val active = i == selected
                val color = if (active) MaterialTheme.colorScheme.primary else apple.secondaryLabel
                Column(
                    Modifier.weight(1f).fillMaxHeight().padding(vertical = 6.dp).clip(CircleShape)
                        .background(if (active) MaterialTheme.colorScheme.primary.copy(alpha = 0.12f) else Color.Transparent)
                        .selectable(selected = active, role = Role.Tab, onClick = { onSelect(t) }),
                    horizontalAlignment = Alignment.CenterHorizontally,
                    verticalArrangement = Arrangement.Center,
                ) {
                    Icon(t.icon, contentDescription = null, tint = color, modifier = Modifier.size(24.dp))
                    Text(tr(t.fr, t.en), color = color, style = MaterialTheme.typography.labelSmall.copy(fontSize = 10.sp), maxLines = 1)
                }
            }
        }
    }
}
