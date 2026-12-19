package com.smktech.livareo.ui.screens

import android.annotation.SuppressLint
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.List
import androidx.compose.material.icons.filled.CenterFocusStrong
import androidx.compose.material.icons.filled.Close
import androidx.compose.material.icons.filled.Fullscreen
import androidx.compose.material.icons.filled.FullscreenExit
import androidx.compose.material.icons.filled.MyLocation
import com.smktech.livareo.ui.components.Button
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import com.smktech.livareo.ui.components.OutlinedButton
import androidx.compose.material3.Scaffold
import androidx.compose.material3.SmallFloatingActionButton
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalLifecycleOwner
import androidx.compose.ui.unit.dp
import androidx.compose.ui.viewinterop.AndroidView
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.LifecycleEventObserver
import androidx.lifecycle.SavedStateHandle
import androidx.lifecycle.ViewModel
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewModelScope
import androidx.navigation.NavHostController
import com.smktech.livareo.data.db.StopEntity
import com.smktech.livareo.data.db.TourWithStops
import com.smktech.livareo.data.db.toLocalTimeText
import com.smktech.livareo.data.remote.Polyline
import com.smktech.livareo.data.repo.SettingsRepository
import com.smktech.livareo.data.repo.TourRepository
import com.smktech.livareo.domain.model.Priority
import com.smktech.livareo.domain.model.StopStatus
import com.smktech.livareo.platform.LocationProvider
import com.smktech.livareo.platform.NavApp
import com.smktech.livareo.platform.NavigationLauncher
import com.smktech.livareo.ui.components.LivareoTopBar
import com.smktech.livareo.ui.components.SectionCard
import com.smktech.livareo.ui.components.StatusChip
import com.smktech.livareo.ui.components.tr
import com.smktech.livareo.ui.navigation.Routes
import com.smktech.livareo.ui.theme.Brand
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.map
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch
import org.maplibre.android.camera.CameraPosition
import org.maplibre.android.camera.CameraUpdateFactory
import org.maplibre.android.geometry.LatLng as MlLatLng
import org.maplibre.android.geometry.LatLngBounds
import org.maplibre.android.location.LocationComponentActivationOptions
import org.maplibre.android.location.modes.CameraMode
import org.maplibre.android.location.modes.RenderMode
import org.maplibre.android.maps.MapLibreMap
import org.maplibre.android.maps.MapView
import org.maplibre.android.maps.Style
import org.maplibre.android.style.expressions.Expression
import org.maplibre.android.style.layers.CircleLayer
import org.maplibre.android.style.layers.LineLayer
import org.maplibre.android.style.layers.Property
import org.maplibre.android.style.layers.PropertyFactory
import org.maplibre.android.style.layers.SymbolLayer
import org.maplibre.android.style.sources.GeoJsonOptions
import org.maplibre.android.style.sources.GeoJsonSource
import org.maplibre.geojson.Feature
import org.maplibre.geojson.FeatureCollection
import org.maplibre.geojson.LineString
import org.maplibre.geojson.Point
import javax.inject.Inject

@HiltViewModel
class MapViewModel @Inject constructor(
    savedState: SavedStateHandle,
    private val repo: TourRepository,
    settings: SettingsRepository,
    private val location: LocationProvider,
) : ViewModel() {
    private val tourId: String = savedState.get<String>("tourId")!!
    val tour = repo.observeTour(tourId).stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), null)
    val styleUrl = settings.settings.map { it.mapStyleUrl }.stateIn(viewModelScope, SharingStarted.Eagerly, null)
    val hasLocation get() = location.hasPermission()
    fun toggleLock(s: StopEntity) = viewModelScope.launch { repo.toggleLock(s.id) }

    /** Réorganisation manuelle : livrer cet arrêt juste après les arrêts déjà traités. */
    fun deliverNext(s: StopEntity) = viewModelScope.launch {
        val list = tour.value?.ordered?.toMutableList() ?: return@launch
        list.remove(list.first { it.id == s.id })
        val firstPending = list.indexOfFirst { !it.status.isFinal }.let { if (it < 0) list.size else it }
        list.add(firstPending, s)
        repo.reorder(tourId, list.map { it.id })
    }
}

private fun hex(c: Color) = String.format("#%06X", 0xFFFFFF and c.toArgb())

/** Écran 11 : carte de la tournée (MapLibre, données © OpenStreetMap). */
@Composable
fun MapScreen(tourId: String, nav: NavHostController, vm: MapViewModel = hiltViewModel()) {
    val tw by vm.tour.collectAsStateWithLifecycle()
    val styleUrl by vm.styleUrl.collectAsStateWithLifecycle()
    var selected by remember { mutableStateOf<String?>(null) }
    var fullscreen by remember { mutableStateOf(false) }
    var map by remember { mutableStateOf<MapLibreMap?>(null) }
    var styleReady by remember { mutableStateOf<Style?>(null) }
    var fitted by remember { mutableStateOf(false) }
    val context = LocalContext.current
    val locPerm = rememberPermissionLauncher(android.Manifest.permission.ACCESS_FINE_LOCATION) { granted ->
        if (granted) styleReady?.let { st -> map?.let { enableLocation(context, it, st, follow = true) } }
    }
    Scaffold(topBar = {
        if (!fullscreen) LivareoTopBar(tw?.tour?.name ?: tr("Carte", "Map"), onBack = { nav.popBackStack() }) {
            IconButton(onClick = { nav.popBackStack() }) { Icon(Icons.AutoMirrored.Filled.List, tr("Vue liste", "List view")) }
        }
    }) { pad ->
        Box(Modifier.fillMaxSize().padding(if (fullscreen) androidx.compose.foundation.layout.PaddingValues(0.dp) else pad)) {
            val url = styleUrl
            if (url != null) MapLibreView(
                styleUrl = url,
                onReady = { m, s -> map = m; styleReady = s; if (vm.hasLocation) enableLocation(context, m, s, follow = false) },
                onStopClick = { selected = it },
            )
            val t = tw
            LaunchedEffect(t, styleReady) {
                val m = map; val s = styleReady
                if (t != null && m != null && s != null) {
                    renderTour(s, t)
                    if (!fitted) { fitTour(m, t); fitted = true }
                }
            }
            Column(Modifier.align(Alignment.TopEnd).statusBarsPadding().padding(12.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                SmallFloatingActionButton(onClick = { fullscreen = !fullscreen }) { Icon(if (fullscreen) Icons.Filled.FullscreenExit else Icons.Filled.Fullscreen, tr("Plein écran", "Full screen")) }
                SmallFloatingActionButton(onClick = { t?.let { tt -> map?.let { fitTour(it, tt) } } }) { Icon(Icons.Filled.CenterFocusStrong, tr("Voir toute la tournée", "Fit route")) }
                SmallFloatingActionButton(onClick = { locPerm() }) { Icon(Icons.Filled.MyLocation, tr("Recentrer sur ma position", "Recentre on me")) }
            }
            Text(
                "© OpenStreetMap contributors · OpenFreeMap" + if (t?.tour?.routeGeometry == null) tr(" · tracé indicatif (lignes droites)", " · indicative lines") else "",
                Modifier.align(Alignment.BottomStart).navigationBarsPadding().background(Color.White.copy(alpha = 0.8f)).padding(horizontal = 6.dp, vertical = 2.dp),
                style = MaterialTheme.typography.labelSmall, color = Color(0xFF111827),
            )
            val stop = t?.stops?.firstOrNull { it.id == selected }
            if (stop != null) {
                val number = t.ordered.indexOf(stop) + 1
                Box(Modifier.align(Alignment.BottomCenter).navigationBarsPadding().padding(12.dp, 12.dp, 12.dp, 28.dp)) {
                    SectionCard {
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            Column(Modifier.weight(1f)) {
                                Text("$number. ${stop.title}", style = MaterialTheme.typography.titleMedium)
                                Text(stop.fullAddress, style = MaterialTheme.typography.bodySmall)
                                Text(listOfNotNull(stop.window.describe().ifBlank { null }, stop.etaEpoch?.let { "ETA " + it.toLocalTimeText() }, "${stop.parcelCount} colis").joinToString(" · "),
                                    style = MaterialTheme.typography.labelMedium)
                            }
                            StatusChip(stop.status)
                            IconButton(onClick = { selected = null }) { Icon(Icons.Filled.Close, tr("Fermer", "Close")) }
                        }
                        Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                            Button(onClick = { nav.navigate(Routes.StopDetail(stop.id)) }, Modifier.weight(1f)) { Text(tr("Fiche", "Details")) }
                            OutlinedButton(onClick = { NavigationLauncher.launch(context, NavApp.GOOGLE_MAPS, stop.navigationTarget, stop.fullAddress) }, Modifier.weight(1f)) { Text(tr("Naviguer", "Navigate")) }
                        }
                        Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                            OutlinedButton(onClick = { vm.deliverNext(stop) }, Modifier.weight(1f), enabled = !stop.status.isFinal) { Text(tr("Livrer ensuite", "Deliver next")) }
                            OutlinedButton(onClick = { vm.toggleLock(stop) }, Modifier.weight(1f)) { Text(if (stop.locked) tr("Déverrouiller", "Unlock") else tr("Verrouiller", "Lock")) }
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun MapLibreView(styleUrl: String, onReady: (MapLibreMap, Style) -> Unit, onStopClick: (String?) -> Unit) {
    val context = LocalContext.current
    val owner = LocalLifecycleOwner.current
    // Initialisation native de MapLibre seulement à l'ouverture de la carte (démarrage de l'appli plus rapide).
    val mapView = remember { org.maplibre.android.MapLibre.getInstance(context.applicationContext); MapView(context).apply { onCreate(null) } }
    DisposableEffect(owner) {
        val obs = LifecycleEventObserver { _, e ->
            when (e) {
                Lifecycle.Event.ON_START -> mapView.onStart()
                Lifecycle.Event.ON_RESUME -> mapView.onResume()
                Lifecycle.Event.ON_PAUSE -> mapView.onPause()
                Lifecycle.Event.ON_STOP -> mapView.onStop()
                else -> {}
            }
        }
        owner.lifecycle.addObserver(obs)
        onDispose { owner.lifecycle.removeObserver(obs); mapView.onStop(); mapView.onDestroy() }
    }
    LaunchedEffect(styleUrl) {
        mapView.getMapAsync { m ->
            m.cameraPosition = CameraPosition.Builder().target(MlLatLng(46.6, 2.4)).zoom(5.0).build()
            m.uiSettings.isRotateGesturesEnabled = false
            m.setStyle(Style.Builder().fromUri(styleUrl)) { style ->
                setupLayers(style)
                onReady(m, style)
            }
            m.addOnMapClickListener { p ->
                val f = m.queryRenderedFeatures(m.projection.toScreenLocation(p), "stops-circle").firstOrNull()
                val cluster = m.queryRenderedFeatures(m.projection.toScreenLocation(p), "clusters").firstOrNull()
                if (cluster != null) {
                    m.easeCamera(CameraUpdateFactory.newLatLngZoom(p, m.cameraPosition.zoom + 2), 400); true
                } else { onStopClick(f?.getStringProperty("id")); f != null }
            }
        }
    }
    AndroidView({ mapView }, Modifier.fillMaxSize())
}

private fun setupLayers(style: Style) {
    style.addSource(GeoJsonSource("route-src", FeatureCollection.fromFeatures(emptyList())))
    style.addSource(GeoJsonSource("stops", FeatureCollection.fromFeatures(emptyList()), GeoJsonOptions().withCluster(true).withClusterMaxZoom(11).withClusterRadius(45)))
    style.addSource(GeoJsonSource("ends", FeatureCollection.fromFeatures(emptyList())))
    style.addLayer(LineLayer("route", "route-src").withProperties(
        PropertyFactory.lineColor(Expression.get("color")), PropertyFactory.lineWidth(5f),
        PropertyFactory.lineCap(Property.LINE_CAP_ROUND), PropertyFactory.lineJoin(Property.LINE_JOIN_ROUND),
        PropertyFactory.lineOpacity(0.85f),
    ))
    style.addLayer(CircleLayer("clusters", "stops").withFilter(Expression.has("point_count")).withProperties(
        PropertyFactory.circleColor(hex(Brand.Navy)), PropertyFactory.circleRadius(20f),
        PropertyFactory.circleStrokeColor("#FFFFFF"), PropertyFactory.circleStrokeWidth(2f),
    ))
    style.addLayer(SymbolLayer("cluster-count", "stops").withFilter(Expression.has("point_count")).withProperties(
        PropertyFactory.textField(Expression.toString(Expression.get("point_count"))), PropertyFactory.textColor("#FFFFFF"),
        PropertyFactory.textSize(13f), PropertyFactory.textFont(arrayOf("Noto Sans Bold")), PropertyFactory.textAllowOverlap(true),
    ))
    style.addLayer(CircleLayer("stops-circle", "stops").withFilter(Expression.not(Expression.has("point_count"))).withProperties(
        PropertyFactory.circleColor(Expression.get("color")), PropertyFactory.circleRadius(13f),
        PropertyFactory.circleStrokeColor(Expression.get("stroke")), PropertyFactory.circleStrokeWidth(Expression.get("strokeWidth")),
    ))
    style.addLayer(SymbolLayer("stops-label", "stops").withFilter(Expression.not(Expression.has("point_count"))).withProperties(
        PropertyFactory.textField(Expression.get("label")), PropertyFactory.textColor("#FFFFFF"), PropertyFactory.textSize(12f),
        PropertyFactory.textFont(arrayOf("Noto Sans Bold")), PropertyFactory.textAllowOverlap(true), PropertyFactory.textIgnorePlacement(true),
    ))
    style.addLayer(CircleLayer("ends-circle", "ends").withProperties(
        PropertyFactory.circleColor(hex(Brand.Navy)), PropertyFactory.circleRadius(11f),
        PropertyFactory.circleStrokeColor(hex(Brand.Turquoise)), PropertyFactory.circleStrokeWidth(3f),
    ))
    style.addLayer(SymbolLayer("ends-label", "ends").withProperties(
        PropertyFactory.textField(Expression.get("label")), PropertyFactory.textColor("#FFFFFF"), PropertyFactory.textSize(11f),
        PropertyFactory.textFont(arrayOf("Noto Sans Bold")), PropertyFactory.textAllowOverlap(true),
    ))
}

private fun renderTour(style: Style, tw: TourWithStops) {
    val ordered = tw.ordered
    val next = ordered.firstOrNull { !it.status.isFinal }
    val features = ordered.mapIndexedNotNull { i, s ->
        val p = s.position ?: return@mapIndexedNotNull null
        val color = when {
            s.status == StopStatus.DELIVERED -> Brand.Success
            s.status.isFailure -> Brand.Danger
            s.status == StopStatus.CANCELLED -> Color(0xFF6B7280)
            s.priority == Priority.URGENT || s.window.effectiveEnd != null -> Brand.Warning
            else -> Brand.Blue
        }
        Feature.fromGeometry(Point.fromLngLat(p.lng, p.lat)).apply {
            addStringProperty("id", s.id)
            addStringProperty("label", (i + 1).toString())
            addStringProperty("color", hex(color))
            addStringProperty("stroke", if (s.id == next?.id) hex(Brand.Turquoise) else "#FFFFFF")
            addNumberProperty("strokeWidth", if (s.id == next?.id) 4f else 2f)
        }
    }
    (style.getSource("stops") as? GeoJsonSource)?.setGeoJson(FeatureCollection.fromFeatures(features))
    val ends = buildList {
        tw.tour.start?.let { add(Feature.fromGeometry(Point.fromLngLat(it.lng, it.lat)).apply { addStringProperty("label", "D") }) }
        tw.tour.end?.takeIf { it != tw.tour.start }?.let { add(Feature.fromGeometry(Point.fromLngLat(it.lng, it.lat)).apply { addStringProperty("label", "F") }) }
    }
    (style.getSource("ends") as? GeoJsonSource)?.setGeoJson(FeatureCollection.fromFeatures(ends))
    val routeFeatures = tw.tour.routeGeometry?.split("|")?.filter { it.isNotBlank() }?.map { enc ->
        Feature.fromGeometry(LineString.fromLngLats(Polyline.decode(enc).map { Point.fromLngLat(it.lng, it.lat) })).apply { addStringProperty("color", hex(Brand.Blue)) }
    } ?: run {
        // Sans géométrie routière : tracé indicatif en lignes droites (signalé à l'écran).
        val pts = buildList { tw.tour.start?.let { add(it) }; ordered.mapNotNull { it.position }.forEach { add(it) } }
        if (pts.size >= 2) listOf(Feature.fromGeometry(LineString.fromLngLats(pts.map { Point.fromLngLat(it.lng, it.lat) })).apply { addStringProperty("color", "#94A3B8") }) else emptyList()
    }
    (style.getSource("route-src") as? GeoJsonSource)?.setGeoJson(FeatureCollection.fromFeatures(routeFeatures))
}

private fun fitTour(map: MapLibreMap, tw: TourWithStops) {
    val pts = tw.stops.mapNotNull { it.position } + listOfNotNull(tw.tour.start)
    when {
        pts.size >= 2 -> map.easeCamera(CameraUpdateFactory.newLatLngBounds(LatLngBounds.Builder().includes(pts.map { MlLatLng(it.lat, it.lng) }).build(), 90), 600)
        pts.size == 1 -> map.easeCamera(CameraUpdateFactory.newLatLngZoom(MlLatLng(pts[0].lat, pts[0].lng), 14.0), 600)
    }
}

@SuppressLint("MissingPermission")
private fun enableLocation(context: android.content.Context, map: MapLibreMap, style: Style, follow: Boolean) {
    runCatching {
        val lc = map.locationComponent
        if (!lc.isLocationComponentActivated) lc.activateLocationComponent(LocationComponentActivationOptions.builder(context, style).build())
        lc.isLocationComponentEnabled = true
        lc.renderMode = RenderMode.COMPASS
        if (follow) lc.cameraMode = CameraMode.TRACKING
    }
}

/** Placement manuel : la croix au centre de la carte désigne le point (livraison ou accès : portail, quai). */
@Composable
fun PickPointScreen(lat: Double?, lng: Double?, mode: String, nav: NavHostController) {
    val context = LocalContext.current
    var map by remember { mutableStateOf<MapLibreMap?>(null) }
    val styleUrl = remember { com.smktech.livareo.BuildConfig.DEFAULT_MAP_STYLE }
    val access = mode == "ACCESS"
    Scaffold(topBar = {
        LivareoTopBar(if (access) tr("Point d'accès", "Access point") else tr("Placer le point", "Place the pin"), onBack = { nav.popBackStack() })
    }) { pad ->
        Box(Modifier.fillMaxSize().padding(pad)) {
            MapLibreView(styleUrl, onReady = { m, s ->
                map = m
                if (lat != null && lng != null) m.cameraPosition = CameraPosition.Builder().target(MlLatLng(lat, lng)).zoom(17.0).build()
                else if (com.smktech.livareo.platform.LocationProvider(context.applicationContext).hasPermission()) enableLocation(context, m, s, follow = true)
            }, onStopClick = {})
            Icon(Icons.Filled.CenterFocusStrong, null, Modifier.align(Alignment.Center), tint = Brand.Blue)
            Column(Modifier.align(Alignment.BottomCenter).navigationBarsPadding().padding(16.dp).fillMaxWidth()) {
                SectionCard {
                    Text(
                        if (access) tr("Déplacez la carte pour placer la croix sur l'entrée à utiliser (portail, quai, accès livraison). La navigation guidera vers ce point.",
                            "Move the map to put the cross on the entrance to use. Navigation will guide to this point.")
                        else tr("Déplacez la carte pour placer la croix sur le lieu exact de livraison.", "Move the map to put the cross on the exact delivery spot."),
                        style = MaterialTheme.typography.bodySmall,
                    )
                    Button(onClick = {
                        val t = map?.cameraPosition?.target ?: return@Button
                        nav.previousBackStackEntry?.savedStateHandle?.set("picked_$mode", "${t.latitude},${t.longitude}")
                        nav.popBackStack()
                    }, Modifier.fillMaxWidth(), enabled = map != null) { Text(tr("Valider ce point", "Confirm this point")) }
                }
            }
            Text("© OpenStreetMap contributors", Modifier.align(Alignment.TopStart).background(Color.White.copy(alpha = 0.8f)).padding(4.dp),
                style = MaterialTheme.typography.labelSmall, color = Color(0xFF111827))
        }
    }
}
