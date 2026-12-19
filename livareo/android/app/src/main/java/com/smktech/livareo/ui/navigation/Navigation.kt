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
import androidx.compose.material3.NavigationBar
import androidx.compose.material3.NavigationBarItem
import androidx.compose.material3.Scaffold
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
    Scaffold(
        bottomBar = {
            if (showBar) NavigationBar {
                tabs.forEach { t ->
                    val selected = dest?.hierarchy?.any { it.hasRoute(t.route::class) } == true
                    NavigationBarItem(
                        selected = selected,
                        onClick = {
                            nav.navigate(t.route) {
                                popUpTo(nav.graph.findStartDestination().id) { saveState = true }
                                launchSingleTop = true
                                restoreState = true
                            }
                        },
                        icon = { Icon(t.icon, contentDescription = null) },
                        label = { Text(tr(t.fr, t.en)) },
                    )
                }
            }
        },
    ) { padding ->
        NavHost(nav, startDestination = Routes.Home, modifier = Modifier.padding(bottom = if (showBar) padding.calculateBottomPadding() else androidx.compose.ui.unit.Dp(0f))) {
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
    }
}
