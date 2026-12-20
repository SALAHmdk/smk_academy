package com.smktech.livareo.ui.screens

import com.smktech.livareo.data.remote.withColons
import android.content.Context
import android.content.Intent
import android.net.Uri
import androidx.compose.foundation.Image
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.selection.selectable
import androidx.compose.ui.semantics.Role
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.HelpOutline
import androidx.compose.material.icons.filled.Business
import androidx.compose.material.icons.filled.DeleteForever
import androidx.compose.material.icons.filled.Download
import androidx.compose.material.icons.filled.History
import androidx.compose.material.icons.filled.Info
import androidx.compose.material.icons.filled.Lock
import androidx.compose.material.icons.filled.Place
import androidx.compose.material.icons.filled.Settings
import com.smktech.livareo.ui.components.Button
import com.smktech.livareo.ui.components.FilterChip
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.IconButton
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import com.smktech.livareo.ui.components.OutlinedButton
import androidx.compose.material3.TextField
import androidx.compose.material3.Scaffold
import com.smktech.livareo.ui.components.Slider
import com.smktech.livareo.ui.components.Switch
import androidx.compose.material3.Text
import com.smktech.livareo.ui.components.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.text.input.PasswordVisualTransformation
import androidx.compose.ui.unit.dp
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.lifecycle.ViewModel
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewModelScope
import androidx.navigation.NavHostController
import com.smktech.livareo.BuildConfig
import com.smktech.livareo.R
import com.smktech.livareo.data.db.PlaceEntity
import com.smktech.livareo.data.files.FileExporter
import com.smktech.livareo.data.repo.AnnouncementDetail
import com.smktech.livareo.data.repo.AppLanguage
import com.smktech.livareo.data.repo.AppSettings
import com.smktech.livareo.data.repo.OptimizerChoice
import com.smktech.livareo.data.repo.SettingsRepository
import com.smktech.livareo.data.repo.ThemeMode
import com.smktech.livareo.data.repo.TourRepository
import com.smktech.livareo.data.sync.BackendClient
import com.smktech.livareo.data.sync.SecureTokenStore
import com.smktech.livareo.data.sync.SyncWorker
import com.smktech.livareo.domain.model.OptimizationMode
import com.smktech.livareo.ui.components.BannerKind
import com.smktech.livareo.ui.components.BrandTopBar
import com.smktech.livareo.ui.components.ConfirmDialog
import com.smktech.livareo.ui.components.InfoBanner
import com.smktech.livareo.ui.components.LabeledField
import com.smktech.livareo.ui.components.LivareoTopBar
import com.smktech.livareo.ui.components.SectionCard
import com.smktech.livareo.ui.components.SettingRow
import com.smktech.livareo.ui.components.tr
import com.smktech.livareo.ui.navigation.Routes
import dagger.hilt.android.lifecycle.HiltViewModel
import dagger.hilt.android.qualifiers.ApplicationContext
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch
import javax.inject.Inject

@HiltViewModel
class ProfileViewModel @Inject constructor(
    private val settingsRepo: SettingsRepository,
    private val repo: TourRepository,
    private val backend: BackendClient,
    private val tokens: SecureTokenStore,
    private val exporter: FileExporter,
    @ApplicationContext private val context: Context,
) : ViewModel() {
    val settings = settingsRepo.settings.stateIn(viewModelScope, SharingStarted.Eagerly, null)
    val places = repo.observePlaces().stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())
    val pendingSync = repo.observePendingSync().stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), 0)

    fun update(t: (AppSettings) -> AppSettings) = viewModelScope.launch { settingsRepo.update(t) }
    fun addPlace(p: PlaceEntity) = viewModelScope.launch { repo.savePlace(p) }
    fun deletePlace(id: String) = viewModelScope.launch { repo.deletePlace(id) }

    /** Connexion au backend SMKTECH : seul le jeton est conservé, chiffré par une clé Android Keystore. */
    fun login(url: String, email: String, password: String, onResult: (String?) -> Unit) = viewModelScope.launch {
        runCatching { backend.login(url.trimEnd('/'), email.trim(), password) }
            .onSuccess { token ->
                tokens.save(token)
                settingsRepo.update { it.copy(backendUrl = url.trimEnd('/'), accountEmail = email.trim()) }
                SyncWorker.enqueue(context)
                onResult(null)
            }
            .onFailure { onResult(it.message ?: "Connexion impossible") }
    }

    fun logout() = viewModelScope.launch { tokens.clear(); settingsRepo.update { it.copy(accountEmail = null) } }
    fun syncNow() = SyncWorker.enqueue(context)

    fun exportAll(onIntent: (Intent) -> Unit) = viewModelScope.launch {
        val f = exporter.json("livareo_export_${java.time.LocalDate.now()}.json", repo.exportAllJson())
        onIntent(exporter.shareIntent(f, "application/json"))
    }

    fun wipeAll(onDone: () -> Unit) = viewModelScope.launch {
        repo.wipeAll(); tokens.clear()
        context.getSharedPreferences("loading_checklist", Context.MODE_PRIVATE).edit().clear().apply()
        settingsRepo.update { AppSettings(onboardingDone = true, lastSeenVersionCode = com.smktech.livareo.BuildConfig.VERSION_CODE) }
        onDone()
    }

    fun applyRetention(days: Int) = viewModelScope.launch { repo.applyRetention(days) }
}

private fun String.toDoubleOrNullFr() = replace(',', '.').trim().toDoubleOrNull()

// ============================================================ Écran 20 : profil et véhicule

@Composable
fun ProfileScreen(nav: NavHostController, vm: ProfileViewModel = hiltViewModel()) {
    val s by vm.settings.collectAsStateWithLifecycle()
    val places by vm.places.collectAsStateWithLifecycle()
    val pending by vm.pendingSync.collectAsStateWithLifecycle()
    val set = s ?: return
    Scaffold(topBar = {
        BrandTopBar(tr("Profil", "Profile")) { IconButton(onClick = { nav.navigate(Routes.Settings) }) { Icon(Icons.Filled.Settings, tr("Réglages", "Settings")) } }
    }) { pad ->
        Column(Modifier.fillMaxSize().padding(pad).verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            SectionCard(title = tr("Livreur", "Driver")) {
                DeferredField(set.driverName, tr("Nom affiché", "Display name")) { v -> vm.update { it.copy(driverName = v) } }
                DeferredField(set.companyName, tr("Société / donneur d'ordre", "Company")) { v -> vm.update { it.copy(companyName = v) } }
            }
            SectionCard(title = tr("Véhicule", "Vehicle")) {
                DeferredField(set.vehicleName, tr("Modèle", "Model")) { v -> vm.update { it.copy(vehicleName = v) } }
                DeferredField(set.vehiclePlate, tr("Immatriculation", "Plate")) { v -> vm.update { it.copy(vehiclePlate = v) } }
                DeferredField(set.consumptionL100?.toString().orEmpty(), tr("Consommation réelle (L/100 km)", "Real consumption (L/100 km)"), KeyboardType.Decimal) { v -> vm.update { it.copy(consumptionL100 = v.toDoubleOrNullFr()) } }
                DeferredField(set.fuelPricePerL?.toString().orEmpty(), tr("Prix du carburant (€/L)", "Fuel price (€/L)"), KeyboardType.Decimal) { v -> vm.update { it.copy(fuelPricePerL = v.toDoubleOrNullFr()) } }
                DeferredField(set.hourlyCost?.toString().orEmpty(), tr("Coût horaire (€/h, mode économique)", "Hourly cost (€/h)"), KeyboardType.Decimal) { v -> vm.update { it.copy(hourlyCost = v.toDoubleOrNullFr()) } }
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Text(tr("Limiter la capacité (colis)", "Limit capacity (parcels)"), Modifier.weight(1f))
                    Switch(set.capacityEnabled, { c -> vm.update { it.copy(capacityEnabled = c) } })
                }
                if (set.capacityEnabled) DeferredField(set.capacityParcels?.toString().orEmpty(), tr("Capacité maximale (colis)", "Max capacity (parcels)"), KeyboardType.Number) { v -> vm.update { it.copy(capacityParcels = v.trim().toIntOrNull()) } }
                Text(tr("Sans consommation et prix renseignés, aucun coût carburant n'est affiché.", "Without consumption and price, no fuel cost is shown."), style = MaterialTheme.typography.bodySmall)
            }
            SectionCard(title = tr("Dépôts et lieux favoris", "Depots & favourite places")) {
                places.forEach { p ->
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Icon(Icons.Filled.Place, null)
                        Column(Modifier.weight(1f).padding(start = 8.dp)) { Text(p.label); Text(p.address, style = MaterialTheme.typography.bodySmall) }
                        TextButton(onClick = { vm.deletePlace(p.id) }) { Text(tr("Retirer", "Remove")) }
                    }
                }
                var label by remember { mutableStateOf("") }
                LabeledField(label, { label = it }, tr("Nom du nouveau lieu (ex. Dépôt Nord)", "New place name"))
                AddressSearchField(tr("Adresse du lieu", "Place address"), onPick = { c ->
                    vm.addPlace(PlaceEntity(label = label.ifBlank { c.label }, address = c.label, lat = c.lat, lng = c.lng)); label = ""
                }, key = "profile-place")
            }
            AccountCard(set, pending, vm)
            SectionCard {
                SettingRow(tr("Historique", "History"), icon = Icons.Filled.History, onClick = { nav.navigate(Routes.History) })
                SettingRow(tr("Réglages", "Settings"), icon = Icons.Filled.Settings, onClick = { nav.navigate(Routes.Settings) })
                SettingRow(tr("Confidentialité et données", "Privacy & data"), icon = Icons.Filled.Lock, onClick = { nav.navigate(Routes.Privacy) })
                SettingRow(tr("À propos de SMKTECH", "About SMKTECH"), icon = Icons.Filled.Info, onClick = { nav.navigate(Routes.About) })
            }
            Text("© SMKTECH — Tous droits réservés.", style = MaterialTheme.typography.labelSmall, modifier = Modifier.align(Alignment.CenterHorizontally))
        }
    }
}

@Composable
private fun AccountCard(set: AppSettings, pending: Int, vm: ProfileViewModel) {
    SectionCard(title = tr("Compte et synchronisation (facultatif)", "Account & sync (optional)")) {
        if (set.accountEmail != null) {
            Text(tr("Connecté : ", "Signed in: ") + set.accountEmail)
            Text(tr("Serveur : ", "Server: ") + set.backendUrl, style = MaterialTheme.typography.bodySmall)
            Text(tr("$pending modification(s) en attente d'envoi", "$pending change(s) waiting to sync"), style = MaterialTheme.typography.bodySmall)
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                OutlinedButton(onClick = vm::syncNow) { Text(tr("Synchroniser", "Sync now")) }
                TextButton(onClick = vm::logout) { Text(tr("Se déconnecter", "Sign out")) }
            }
        } else {
            Text(tr("Livaréo fonctionne entièrement sans compte : vos données restent sur ce téléphone. Un compte n'est utile que pour synchroniser avec le serveur Livaréo de votre entreprise.",
                "Livaréo works fully without an account: your data stays on this phone. An account is only needed to sync with your company's Livaréo server."), style = MaterialTheme.typography.bodySmall)
            var url by remember { mutableStateOf(set.backendUrl) }
            var email by remember { mutableStateOf("") }
            var password by remember { mutableStateOf("") }
            var msg by remember { mutableStateOf<String?>(null) }
            var busy by remember { mutableStateOf(false) }
            LabeledField(url, { url = it }, tr("Adresse du serveur (https://…)", "Server URL (https://…)"), keyboard = KeyboardType.Uri)
            LabeledField(email, { email = it }, tr("E-mail", "Email"), keyboard = KeyboardType.Email)
            TextField(password, { password = it }, label = { Text(tr("Mot de passe", "Password")) }, singleLine = true, shape = MaterialTheme.shapes.medium, colors = com.smktech.livareo.ui.components.appleFieldColors(),
                visualTransformation = PasswordVisualTransformation(), keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Password), modifier = Modifier.fillMaxWidth())
            msg?.let { InfoBanner(it, kind = BannerKind.ERROR) }
            Button(onClick = {
                busy = true; msg = null
                vm.login(url, email, password) { err -> busy = false; msg = err; if (err == null) password = "" }
            }, enabled = !busy && url.startsWith("https://") && email.contains("@") && password.isNotEmpty()) { Text(tr("Se connecter", "Sign in")) }
        }
    }
}

/** Champ enregistré à la validation (perte de focus ou bouton), pour éviter une écriture par caractère. */
@Composable
fun DeferredField(value: String, label: String, keyboard: KeyboardType = KeyboardType.Text, onCommit: (String) -> Unit) {
    var text by remember(value) { mutableStateOf(value) }
    Row(verticalAlignment = Alignment.CenterVertically) {
        LabeledField(text, { text = it }, label, Modifier.weight(1f), keyboard = keyboard)
        if (text != value) TextButton(onClick = { onCommit(text) }) { Text("OK") }
    }
}

// ============================================================ Écran 19 : réglages

@Composable
fun SettingsScreen(nav: NavHostController, vm: ProfileViewModel = hiltViewModel()) {
    val s by vm.settings.collectAsStateWithLifecycle()
    val set = s ?: return
    Scaffold(topBar = { LivareoTopBar(tr("Réglages", "Settings"), onBack = { nav.popBackStack() }) }) { pad ->
        Column(Modifier.fillMaxSize().padding(pad).verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            SectionCard(title = tr("Apparence", "Appearance")) {
                Text(tr("Thème", "Theme"), style = MaterialTheme.typography.labelLarge)
                FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) { ThemeMode.entries.forEach { m -> FilterChip(set.theme == m, { vm.update { it.copy(theme = m) } }, label = { Text(m.label) }) } }
                Text(tr("Langue", "Language"), style = MaterialTheme.typography.labelLarge)
                FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) { AppLanguage.entries.forEach { l -> FilterChip(set.language == l, { vm.update { it.copy(language = l) } }, label = { Text(l.label) }) } }
                SwitchRow(tr("Retour haptique", "Haptic feedback"), set.haptics) { c -> vm.update { it.copy(haptics = c) } }
            }
            SectionCard(title = tr("Voix", "Voice")) {
                SwitchRow(tr("Annonces vocales", "Voice announcements"), set.voiceEnabled) { c -> vm.update { it.copy(voiceEnabled = c) } }
                SwitchRow(tr("Mode silencieux", "Silent mode"), set.silentMode) { c -> vm.update { it.copy(silentMode = c) } }
                SwitchRow(tr("Répéter l'adresse", "Repeat address"), set.repeatAddress) { c -> vm.update { it.copy(repeatAddress = c) } }
                SwitchRow(tr("Reconnaissance vocale hors ligne de préférence", "Prefer offline speech recognition"), set.preferOfflineSpeech) { c -> vm.update { it.copy(preferOfflineSpeech = c) } }
                Text(tr("Débit : ", "Rate: ") + "%.1f×".format(set.voiceRate))
                var rate by remember(set.voiceRate) { mutableStateOf(set.voiceRate) }
                Slider(rate, { rate = it }, valueRange = 0.6f..1.6f, steps = 9, onValueChangeFinished = { vm.update { it.copy(voiceRate = rate) } })
                Text(tr("Niveau de détail", "Detail level"), style = MaterialTheme.typography.labelLarge)
                FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) { AnnouncementDetail.entries.forEach { d -> FilterChip(set.voiceDetail == d, { vm.update { it.copy(voiceDetail = d) } }, label = { Text(d.label) }) } }
                Text(tr("Les annonces ne lisent jamais le nom du client, son téléphone ni les codes d'accès. Le micro n'écoute que lorsque vous appuyez sur le bouton.",
                    "Announcements never read the customer's name, phone or access codes. The microphone only listens when you press the button."), style = MaterialTheme.typography.bodySmall)
            }
            SectionCard(title = tr("Alertes de retard", "Late alerts")) {
                SwitchRow(tr("Notifications", "Notifications"), set.notificationsEnabled) { c -> vm.update { it.copy(notificationsEnabled = c) } }
                Text(tr("Première alerte : ${set.alertFirstMin} min avant l'heure limite", "First alert: ${set.alertFirstMin} min before deadline"))
                FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) { listOf(20, 30, 45, 60).forEach { m -> FilterChip(set.alertFirstMin == m, { vm.update { it.copy(alertFirstMin = m) } }, label = { Text("$m min") }) } }
                Text(tr("Seconde alerte : ${set.alertSecondMin} min avant", "Second alert: ${set.alertSecondMin} min before"))
                FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) { listOf(5, 10, 15).forEach { m -> FilterChip(set.alertSecondMin == m, { vm.update { it.copy(alertSecondMin = m) } }, label = { Text("$m min") }) } }
            }
            SectionCard(title = tr("Livraison", "Delivery")) {
                SwitchRow(tr("Livré en un geste (sans photo ni signature)", "One-tap delivered (no photo or signature)"), set.quickDelivery) { c -> vm.update { it.copy(quickDelivery = c) } }
                Text(tr("Activé : « Livré » enregistre l'arrêt aussitôt et passe au suivant. Une photo ou une signature reste possible depuis la fiche de l'arrêt.",
                    "On: “Delivered” saves the stop at once and moves on. A photo or signature remains possible from the stop details."), style = MaterialTheme.typography.bodySmall)
            }
            SectionCard(title = tr("Optimisation", "Optimisation")) {
                Text(tr("Mode par défaut des nouvelles tournées", "Default mode for new routes"), style = MaterialTheme.typography.labelLarge)
                FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) { OptimizationMode.entries.forEach { m -> FilterChip(set.defaultMode == m, { vm.update { it.copy(defaultMode = m) } }, label = { Text(m.label) }) } }
                Text(tr("Moteur", "Engine"), style = MaterialTheme.typography.labelLarge)
                OptimizerChoice.entries.forEach { o ->
                    Row(Modifier.fillMaxWidth().selectable(selected = set.optimizer == o, role = Role.RadioButton, onClick = { vm.update { it.copy(optimizer = o) } }).padding(vertical = 4.dp), verticalAlignment = Alignment.CenterVertically) {
                        androidx.compose.material3.RadioButton(set.optimizer == o, onClick = null); Text(o.label, Modifier.padding(start = 8.dp))
                    }
                }
                DeferredField(set.defaultServiceMin.toString(), tr("Temps d'arrêt par défaut (min)", "Default stop time (min)"), KeyboardType.Number) { v -> v.toIntOrNull()?.let { n -> vm.update { it.copy(defaultServiceMin = n.coerceIn(0, 120)) } } }
            }
            GooglePlacesCard()
            SectionCard(title = tr("Services cartographiques", "Map services")) {
                if (set.usesDemoOsrm) InfoBanner(tr("Le serveur OSRM actuel est le serveur public de démonstration : à réserver aux essais. Installez votre propre OSRM (voir la documentation SMKTECH).",
                    "Current OSRM server is the public demo: for testing only. Host your own OSRM (see SMKTECH docs)."), kind = BannerKind.WARNING)
                DeferredField(set.osrmUrl, tr("Serveur OSRM (matrices et tracés)", "OSRM server"), KeyboardType.Uri) { v -> vm.update { it.copy(osrmUrl = v.trim().trimEnd('/')) } }
                DeferredField(set.osrmMaxTable.toString(), tr("Taille max. d'une requête /table", "Max /table size"), KeyboardType.Number) { v -> v.toIntOrNull()?.let { n -> vm.update { it.copy(osrmMaxTable = n.coerceIn(10, 10_000)) } } }
                DeferredField(set.vroomUrl, tr("Serveur VROOM (vide = moteur local)", "VROOM server (empty = local)"), KeyboardType.Uri) { v -> vm.update { it.copy(vroomUrl = v.trim().trimEnd('/')) } }
                DeferredField(set.mapStyleUrl, tr("Style de carte (URL MapLibre)", "Map style URL"), KeyboardType.Uri) { v -> vm.update { it.copy(mapStyleUrl = v.trim()) } }
                DeferredField(set.satelliteTilesUrl, tr("Imagerie satellite (tuiles {z}/{x}/{y})", "Satellite imagery tiles ({z}/{x}/{y})"), KeyboardType.Uri) { v ->
                    if (v.contains("{z}") && v.contains("{x}") && v.contains("{y}") && v.startsWith("https://")) vm.update { it.copy(satelliteTilesUrl = v.trim()) }
                }
                Text(tr("Par défaut : photographies aériennes IGN (France, environ 20 cm), gratuites et sans clé. Hors de France, renseignez un autre fournisseur de tuiles (HTTPS, avec {z}, {x} et {y}).",
                    "Default: IGN aerial photos (France, ~20 cm), free, no key. Outside France, enter another HTTPS tile provider with {z}, {x}, {y}."), style = MaterialTheme.typography.bodySmall)
                TextButton(onClick = { vm.update { it.copy(osrmUrl = BuildConfig.DEFAULT_OSRM_URL, mapStyleUrl = BuildConfig.DEFAULT_MAP_STYLE, satelliteTilesUrl = BuildConfig.DEFAULT_SATELLITE_TILES, vroomUrl = "", osrmMaxTable = 100) } }) {
                    Text(tr("Rétablir les valeurs par défaut", "Restore defaults"))
                }
                Text(tr("Géocodage : Géoplateforme IGN (data.geopf.fr), service public gratuit, sans clé.", "Geocoding: IGN Géoplateforme (data.geopf.fr), free public service, no key."), style = MaterialTheme.typography.bodySmall)
            }
            SettingRow(tr("Confidentialité et données", "Privacy & data"), icon = Icons.Filled.Lock, onClick = { nav.navigate(Routes.Privacy) })
            SettingRow(tr("À propos", "About"), icon = Icons.Filled.Info, onClick = { nav.navigate(Routes.About) })
        }
    }
}

@Composable
fun SwitchRow(title: String, checked: Boolean, onChange: (Boolean) -> Unit) {
    Row(verticalAlignment = Alignment.CenterVertically) { Text(title, Modifier.weight(1f)); Switch(checked, onChange) }
}

// ============================================================ Écran 21 : à propos de SMKTECH

private val licences = listOf(
    "Données cartographiques" to "© les contributeurs OpenStreetMap, licence ODbL — openstreetmap.org/copyright",
    "Tuiles vectorielles" to "OpenFreeMap (style Liberty), données OpenMapTiles",
    "Géocodage" to "Géoplateforme IGN — Base Adresse Nationale, Licence Ouverte Etalab 2.0",
    "Moteur cartographique" to "MapLibre Native — licence BSD-2",
    "Calcul routier" to "OSRM (BSD-2) et VROOM (BSD-2), auto-hébergeables",
    "Reconnaissance de texte et codes-barres" to "Google ML Kit (modèles embarqués, traitement local)",
    "Police" to "Inter — SIL Open Font License 1.1 (rsms.me/inter)",
    "Bibliothèques Android" to "AndroidX, Jetpack Compose, Kotlin, Hilt, Room, Retrofit, OkHttp, Coil — Apache 2.0",
)

@Composable
fun AboutScreen(nav: NavHostController) {
    val context = LocalContext.current
    Scaffold(topBar = { LivareoTopBar(tr("À propos", "About"), onBack = { nav.popBackStack() }) }) { pad ->
        Column(Modifier.fillMaxSize().padding(pad).verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp), horizontalAlignment = Alignment.CenterHorizontally) {
            Image(painterResource(R.drawable.livareo_logo), "Livaréo", Modifier.size(120.dp))
            Text("Livaréo", style = MaterialTheme.typography.headlineMedium)
            Text("Livrez mieux. Roulez moins.", style = MaterialTheme.typography.titleMedium, color = MaterialTheme.colorScheme.primary)
            Text(tr("Version ", "Version ") + BuildConfig.VERSION_NAME + " (" + BuildConfig.VERSION_CODE + ")", style = MaterialTheme.typography.bodySmall)
            HorizontalDivider()
            Text(tr("Conçue et développée par", "Designed and developed by"), style = MaterialTheme.typography.labelLarge)
            SmktechLogo(Modifier.fillMaxWidth(0.6f))
            Text(tr("Livaréo est une application de SMKTECH pour les livreurs du dernier kilomètre : optimisation de tournées, saisie vocale, lecture d'étiquettes et preuves de livraison.",
                "Livaréo is a SMKTECH app for last-mile drivers: route optimisation, voice entry, label reading and proof of delivery."), style = MaterialTheme.typography.bodyMedium)
            SectionCard(Modifier.fillMaxWidth(), title = tr("Licences et attributions", "Licences & attributions")) {
                licences.forEach { (k, v) -> Column(Modifier.padding(vertical = 3.dp)) { Text(k, style = MaterialTheme.typography.titleSmall); Text(v, style = MaterialTheme.typography.bodySmall) } }
                TextButton(onClick = { runCatching { context.startActivity(Intent(Intent.ACTION_VIEW, Uri.parse("https://www.openstreetmap.org/copyright"))) } }) { Text("openstreetmap.org/copyright") }
            }
            SettingRow(tr("Confidentialité et données", "Privacy & data"), icon = Icons.Filled.Lock, onClick = { nav.navigate(Routes.Privacy) })
            Row(verticalAlignment = Alignment.CenterVertically) { Icon(Icons.Filled.Business, null); Text(" © SMKTECH — Tous droits réservés.", style = MaterialTheme.typography.labelMedium) }
        }
    }
}

// ============================================================ Écran 22 : confidentialité et données

@Composable
fun PrivacyScreen(nav: NavHostController, vm: ProfileViewModel = hiltViewModel()) {
    val s by vm.settings.collectAsStateWithLifecycle()
    val context = LocalContext.current
    var policy by remember { mutableStateOf("") }
    var confirmWipe by remember { mutableStateOf(false) }
    LaunchedEffect(Unit) {
        // Politique modifiable par SMKTECH : app/src/main/assets/privacy_policy_fr.md (et _en.md).
        val lang = if (java.util.Locale.getDefault().language == "en") "en" else "fr"
        policy = runCatching { context.assets.open("privacy_policy_$lang.md").bufferedReader().readText() }.getOrDefault("")
    }
    val set = s ?: return
    Scaffold(topBar = { LivareoTopBar(tr("Confidentialité et données", "Privacy & data"), onBack = { nav.popBackStack() }) }) { pad ->
        Column(Modifier.fillMaxSize().padding(pad).verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            SectionCard(title = tr("Vos réglages", "Your settings")) {
                SwitchRow(tr("Conserver les photos d'étiquettes", "Keep label photos"), set.keepScanPhotos) { c -> vm.update { it.copy(keepScanPhotos = c) } }
                Text(tr("Désactivé par défaut : les photos sont supprimées dès la lecture terminée.", "Off by default: photos are deleted once read."), style = MaterialTheme.typography.bodySmall)
                SwitchRow(tr("Enregistrer la position GPS avec la preuve", "Record GPS with proof"), set.recordProofLocation) { c -> vm.update { it.copy(recordProofLocation = c) } }
                Text(tr("Durée de conservation des tournées terminées : ${set.retentionDays} jours", "Retention of completed routes: ${set.retentionDays} days"), style = MaterialTheme.typography.labelLarge)
                FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    listOf(30, 90, 180, 365).forEach { d -> FilterChip(set.retentionDays == d, { vm.update { it.copy(retentionDays = d) }; vm.applyRetention(d) }, label = { Text("$d j") }) }
                }
            }
            SectionCard(title = tr("Vos droits", "Your rights")) {
                OutlinedButton(onClick = { vm.exportAll { context.startActivity(it) } }, Modifier.fillMaxWidth()) { Icon(Icons.Filled.Download, null); Text(tr(" Exporter toutes mes données (JSON)", " Export all my data (JSON)")) }
                OutlinedButton(onClick = { confirmWipe = true }, Modifier.fillMaxWidth(), colors = androidx.compose.material3.ButtonDefaults.outlinedButtonColors(contentColor = MaterialTheme.colorScheme.error)) {
                    Icon(Icons.Filled.DeleteForever, null); Text(tr(" Supprimer toutes mes données", " Delete all my data"))
                }
            }
            SectionCard(title = tr("Politique de confidentialité", "Privacy policy")) {
                if (policy.isBlank()) Text(tr("Politique indisponible.", "Policy unavailable."))
                else policy.lines().forEach { line ->
                    when {
                        line.startsWith("## ") -> Text(line.removePrefix("## "), style = MaterialTheme.typography.titleSmall, modifier = Modifier.padding(top = 8.dp))
                        line.startsWith("# ") -> Text(line.removePrefix("# "), style = MaterialTheme.typography.titleMedium)
                        line.isNotBlank() -> Text(line.removePrefix("- ").let { if (line.startsWith("- ")) "• $it" else it }, style = MaterialTheme.typography.bodySmall)
                    }
                }
            }
            Row(verticalAlignment = Alignment.CenterVertically) { Icon(Icons.AutoMirrored.Filled.HelpOutline, null); Text(tr(" Contact : SMKTECH, responsable du traitement.", " Contact: SMKTECH, data controller."), style = MaterialTheme.typography.bodySmall) }
        }
    }
    if (confirmWipe) ConfirmDialog(
        tr("Tout supprimer ?", "Delete everything?"),
        tr("Tournées, livraisons, preuves, photos, lieux, caches et connexion seront effacés de ce téléphone. Exportez d'abord si nécessaire. Action irréversible.",
            "Routes, deliveries, proofs, photos, places, caches and sign-in will be erased from this phone. Export first if needed. This cannot be undone."),
        tr("Tout supprimer", "Delete everything"), { confirmWipe = false; vm.wipeAll { nav.popBackStack() } }, { confirmWipe = false }, destructive = true,
    )
}


/** Réglage de la clé Google Places : chiffrée dans l'Android Keystore, jamais affichée en entier. */
@HiltViewModel
class PlacesKeyViewModel @Inject constructor(
    @dagger.hilt.android.qualifiers.ApplicationContext context: android.content.Context,
    private val store: com.smktech.livareo.data.remote.PlacesKeyStore,
    private val places: com.smktech.livareo.data.remote.GooglePlacesClient,
) : ViewModel() {
    val key = store.key
    val packageName: String = context.packageName
    val sha1: String? = com.smktech.livareo.data.remote.signingCertSha1(context)
    val test = kotlinx.coroutines.flow.MutableStateFlow<String?>(null)
    fun save(v: String) { store.save(v); test.value = null }
    fun clear() { store.clear(); test.value = null }
    fun runTest() = viewModelScope.launch {
        test.value = "Test en cours…"
        test.value = runCatching { places.autocomplete("Tour Eiffel", null, places.newSession()) }.fold(
            { if (it.isNotEmpty()) "✓ Clé valide : « ${it.first().title} » trouvé." else "Clé acceptée, mais aucun résultat." },
            { it.message ?: "Erreur inconnue" },
        )
    }
}

@Composable
private fun GooglePlacesCard(vm: PlacesKeyViewModel = hiltViewModel()) {
    val key by vm.key.collectAsStateWithLifecycle()
    val test by vm.test.collectAsStateWithLifecycle()
    var input by remember { mutableStateOf("") }
    SectionCard(title = tr("Recherche de lieux Google Maps", "Google Maps place search")) {
        Text(
            if (key.isNullOrBlank()) tr("Non configurée : la recherche utilise les sources gratuites (IGN, OpenStreetMap), qui ne connaissent pas les noms de commerces.",
                "Not configured: search uses free sources (IGN, OpenStreetMap), which don't know business names.")
            else tr("Activée : mêmes suggestions que Google Maps (commerces, entreprises, enseignes). Clé …${key!!.takeLast(4)}",
                "Enabled: same suggestions as Google Maps. Key …${key!!.takeLast(4)}"),
            style = MaterialTheme.typography.bodyMedium,
        )
        TextField(
            value = input, onValueChange = { input = it.trim() }, singleLine = true,
            label = { Text(tr("Clé d'API Google (AIza…)", "Google API key (AIza…)")) },
            visualTransformation = androidx.compose.ui.text.input.PasswordVisualTransformation(),
            keyboardOptions = androidx.compose.foundation.text.KeyboardOptions(keyboardType = KeyboardType.Password, autoCorrectEnabled = false),
            colors = com.smktech.livareo.ui.components.appleFieldColors(), modifier = Modifier.fillMaxWidth(),
        )
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            Button(onClick = { vm.save(input); input = "" }, enabled = input.length >= 20) { Text(tr("Enregistrer", "Save")) }
            if (!key.isNullOrBlank()) {
                OutlinedButton(onClick = { vm.runTest() }) { Text(tr("Tester", "Test")) }
                TextButton(onClick = { vm.clear() }) { Text(tr("Supprimer", "Remove")) }
            }
        }
        test?.let { Text(it, style = MaterialTheme.typography.bodySmall) }
        Text(
            tr("Pour la restriction « Applications Android » de la clé, dans la console Google Cloud :", "For the key's Android app restriction in Google Cloud console:"),
            style = MaterialTheme.typography.bodySmall,
        )
        androidx.compose.foundation.text.selection.SelectionContainer {
            Text("${vm.packageName}\nSHA-1 : ${vm.sha1?.withColons() ?: "?"}", style = MaterialTheme.typography.bodySmall.copy(fontFamily = androidx.compose.ui.text.font.FontFamily.Monospace))
        }
        Text(
            tr("Google offre chaque mois un quota gratuit largement suffisant pour un livreur ; au-delà, l'usage est facturé par Google sur votre compte. La clé est chiffrée sur ce téléphone et n'est jamais exportée.",
                "Google offers a monthly free quota; beyond it, usage is billed by Google. The key is encrypted on this phone and never exported."),
            style = MaterialTheme.typography.bodySmall,
        )
    }
}
