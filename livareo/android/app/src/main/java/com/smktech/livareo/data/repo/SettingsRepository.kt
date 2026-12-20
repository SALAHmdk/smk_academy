package com.smktech.livareo.data.repo

import android.content.Context
import androidx.datastore.core.DataStore
import androidx.datastore.preferences.core.Preferences
import androidx.datastore.preferences.core.booleanPreferencesKey
import androidx.datastore.preferences.core.doublePreferencesKey
import androidx.datastore.preferences.core.edit
import androidx.datastore.preferences.core.floatPreferencesKey
import androidx.datastore.preferences.core.intPreferencesKey
import androidx.datastore.preferences.core.stringPreferencesKey
import androidx.datastore.preferences.preferencesDataStore
import com.smktech.livareo.BuildConfig
import com.smktech.livareo.domain.model.OptimizationMode
import dagger.hilt.android.qualifiers.ApplicationContext
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.flow.map
import javax.inject.Inject
import javax.inject.Singleton

/** Fond de carte : plan, photo aérienne seule, ou photo aérienne avec rues et noms (hybride). */
enum class MapType(val label: String) { PLAN("Plan"), SATELLITE("Satellite"), HYBRID("Hybride") }
enum class ThemeMode(val label: String) { SYSTEM("Automatique"), LIGHT("Clair"), DARK("Sombre") }
enum class AppLanguage(val label: String, val tag: String?) { SYSTEM("Langue du système", null), FR("Français", "fr"), EN("English", "en") }
enum class AnnouncementDetail(val label: String) { MINIMAL("Essentiel"), NORMAL("Standard"), DETAILED("Détaillé") }
enum class OptimizerChoice(val label: String) {
    AUTO("Automatique (VROOM si configuré, sinon local)"),
    LOCAL("Moteur local Livaréo"),
    VROOM("VROOM (serveur SMKTECH)"),
}

data class AppSettings(
    val onboardingDone: Boolean = false,
    val theme: ThemeMode = ThemeMode.SYSTEM,
    val language: AppLanguage = AppLanguage.SYSTEM,
    val haptics: Boolean = true,
    // Voix
    val voiceEnabled: Boolean = true,
    val voiceRate: Float = 1.0f,
    val voiceDetail: AnnouncementDetail = AnnouncementDetail.NORMAL,
    val repeatAddress: Boolean = false,
    val silentMode: Boolean = false,
    val preferOfflineSpeech: Boolean = true,
    // Alertes
    val alertFirstMin: Int = 30,
    val alertSecondMin: Int = 15,
    val notificationsEnabled: Boolean = true,
    // Optimisation
    val defaultMode: OptimizationMode = OptimizationMode.BALANCED,
    val optimizer: OptimizerChoice = OptimizerChoice.AUTO,
    val defaultServiceMin: Int = 3,
    // Services
    val osrmUrl: String = BuildConfig.DEFAULT_OSRM_URL,
    val osrmMaxTable: Int = 100,
    val vroomUrl: String = "",
    val mapStyleUrl: String = BuildConfig.DEFAULT_MAP_STYLE,
    val mapType: MapType = MapType.PLAN,
    /** Tuiles d'imagerie ({z}/{x}/{y}) ; IGN par défaut. */
    val satelliteTilesUrl: String = BuildConfig.DEFAULT_SATELLITE_TILES,
    val backendUrl: String = "",
    val accountEmail: String? = null,
    // Véhicule et profil
    val driverName: String = "",
    val companyName: String = "",
    val vehicleName: String = "",
    val vehiclePlate: String = "",
    val consumptionL100: Double? = null,
    val fuelPricePerL: Double? = null,
    val capacityParcels: Int? = null,
    val capacityEnabled: Boolean = false,
    val hourlyCost: Double? = null,
    // Données
    val keepScanPhotos: Boolean = false,
    val retentionDays: Int = 90,
    val recordProofLocation: Boolean = true,
    /** « Livré » en un geste, sans photo ni signature (la preuve reste possible depuis la fiche). */
    val quickDelivery: Boolean = true,
    /** Dernière version dont les nouveautés ont été vues (0 = jamais : installation antérieure à 1.1.0). */
    val lastSeenVersionCode: Int = 0,
) {
    /** true si l'URL OSRM est le serveur public de démonstration (réservé aux tests). */
    val usesDemoOsrm: Boolean get() = osrmUrl.contains("router.project-osrm.org")

    /** Coût carburant par km, uniquement si le véhicule est renseigné (aucune estimation inventée). */
    val fuelCostPerKm: Double?
        get() = if (consumptionL100 != null && fuelPricePerL != null) consumptionL100 / 100.0 * fuelPricePerL else null
}

private val Context.dataStore: DataStore<Preferences> by preferencesDataStore(name = "livareo_settings")

@Singleton
class SettingsRepository @Inject constructor(@ApplicationContext private val context: Context) {
    private object K {
        val onboarding = booleanPreferencesKey("onboarding_done")
        val theme = stringPreferencesKey("theme")
        val language = stringPreferencesKey("language")
        val haptics = booleanPreferencesKey("haptics")
        val voiceEnabled = booleanPreferencesKey("voice_enabled")
        val voiceRate = floatPreferencesKey("voice_rate")
        val voiceDetail = stringPreferencesKey("voice_detail")
        val repeatAddress = booleanPreferencesKey("repeat_address")
        val silent = booleanPreferencesKey("silent")
        val offlineSpeech = booleanPreferencesKey("offline_speech")
        val alert1 = intPreferencesKey("alert_first")
        val alert2 = intPreferencesKey("alert_second")
        val notifications = booleanPreferencesKey("notifications")
        val mode = stringPreferencesKey("default_mode")
        val optimizer = stringPreferencesKey("optimizer")
        val service = intPreferencesKey("default_service")
        val osrm = stringPreferencesKey("osrm_url")
        val osrmMax = intPreferencesKey("osrm_max_table")
        val vroom = stringPreferencesKey("vroom_url")
        val mapStyle = stringPreferencesKey("map_style")
        val mapType = stringPreferencesKey("map_type")
        val satellite = stringPreferencesKey("satellite_tiles")
        val backend = stringPreferencesKey("backend_url")
        val account = stringPreferencesKey("account_email")
        val driver = stringPreferencesKey("driver_name")
        val company = stringPreferencesKey("company_name")
        val vehicle = stringPreferencesKey("vehicle_name")
        val plate = stringPreferencesKey("vehicle_plate")
        val consumption = doublePreferencesKey("consumption")
        val fuelPrice = doublePreferencesKey("fuel_price")
        val capacity = intPreferencesKey("capacity")
        val capacityEnabled = booleanPreferencesKey("capacity_enabled")
        val hourly = doublePreferencesKey("hourly_cost")
        val keepPhotos = booleanPreferencesKey("keep_scan_photos")
        val retention = intPreferencesKey("retention_days")
        val proofLocation = booleanPreferencesKey("proof_location")
        val quickDelivery = booleanPreferencesKey("quick_delivery")
        val lastSeen = intPreferencesKey("last_seen_version")
    }

    val settings: Flow<AppSettings> = context.dataStore.data.map { p ->
        val d = AppSettings()
        AppSettings(
            onboardingDone = p[K.onboarding] ?: d.onboardingDone,
            theme = p[K.theme]?.let { runCatching { ThemeMode.valueOf(it) }.getOrNull() } ?: d.theme,
            language = p[K.language]?.let { runCatching { AppLanguage.valueOf(it) }.getOrNull() } ?: d.language,
            haptics = p[K.haptics] ?: d.haptics,
            voiceEnabled = p[K.voiceEnabled] ?: d.voiceEnabled,
            voiceRate = p[K.voiceRate] ?: d.voiceRate,
            voiceDetail = p[K.voiceDetail]?.let { runCatching { AnnouncementDetail.valueOf(it) }.getOrNull() } ?: d.voiceDetail,
            repeatAddress = p[K.repeatAddress] ?: d.repeatAddress,
            silentMode = p[K.silent] ?: d.silentMode,
            preferOfflineSpeech = p[K.offlineSpeech] ?: d.preferOfflineSpeech,
            alertFirstMin = p[K.alert1] ?: d.alertFirstMin,
            alertSecondMin = p[K.alert2] ?: d.alertSecondMin,
            notificationsEnabled = p[K.notifications] ?: d.notificationsEnabled,
            defaultMode = p[K.mode]?.let { runCatching { OptimizationMode.valueOf(it) }.getOrNull() } ?: d.defaultMode,
            optimizer = p[K.optimizer]?.let { runCatching { OptimizerChoice.valueOf(it) }.getOrNull() } ?: d.optimizer,
            defaultServiceMin = p[K.service] ?: d.defaultServiceMin,
            osrmUrl = p[K.osrm] ?: d.osrmUrl,
            osrmMaxTable = p[K.osrmMax] ?: d.osrmMaxTable,
            vroomUrl = p[K.vroom] ?: d.vroomUrl,
            mapStyleUrl = p[K.mapStyle] ?: d.mapStyleUrl,
            mapType = p[K.mapType]?.let { runCatching { MapType.valueOf(it) }.getOrNull() } ?: d.mapType,
            satelliteTilesUrl = p[K.satellite] ?: d.satelliteTilesUrl,
            backendUrl = p[K.backend] ?: d.backendUrl,
            accountEmail = p[K.account],
            driverName = p[K.driver] ?: d.driverName,
            companyName = p[K.company] ?: d.companyName,
            vehicleName = p[K.vehicle] ?: d.vehicleName,
            vehiclePlate = p[K.plate] ?: d.vehiclePlate,
            consumptionL100 = p[K.consumption],
            fuelPricePerL = p[K.fuelPrice],
            capacityParcels = p[K.capacity],
            capacityEnabled = p[K.capacityEnabled] ?: d.capacityEnabled,
            hourlyCost = p[K.hourly],
            keepScanPhotos = p[K.keepPhotos] ?: d.keepScanPhotos,
            retentionDays = p[K.retention] ?: d.retentionDays,
            recordProofLocation = p[K.proofLocation] ?: d.recordProofLocation,
            quickDelivery = p[K.quickDelivery] ?: d.quickDelivery,
            lastSeenVersionCode = p[K.lastSeen] ?: d.lastSeenVersionCode,
        )
    }

    suspend fun current(): AppSettings = settings.first()

    suspend fun update(transform: (AppSettings) -> AppSettings) {
        val s = transform(current())
        context.dataStore.edit { p ->
            p[K.onboarding] = s.onboardingDone
            p[K.theme] = s.theme.name
            p[K.language] = s.language.name
            p[K.haptics] = s.haptics
            p[K.voiceEnabled] = s.voiceEnabled
            p[K.voiceRate] = s.voiceRate
            p[K.voiceDetail] = s.voiceDetail.name
            p[K.repeatAddress] = s.repeatAddress
            p[K.silent] = s.silentMode
            p[K.offlineSpeech] = s.preferOfflineSpeech
            p[K.alert1] = s.alertFirstMin
            p[K.alert2] = s.alertSecondMin
            p[K.notifications] = s.notificationsEnabled
            p[K.mode] = s.defaultMode.name
            p[K.optimizer] = s.optimizer.name
            p[K.service] = s.defaultServiceMin
            p[K.osrm] = s.osrmUrl.trim()
            p[K.osrmMax] = s.osrmMaxTable
            p[K.vroom] = s.vroomUrl.trim()
            p[K.mapStyle] = s.mapStyleUrl.trim()
            p[K.mapType] = s.mapType.name
            p[K.satellite] = s.satelliteTilesUrl.trim()
            p[K.backend] = s.backendUrl.trim()
            if (s.accountEmail != null) p[K.account] = s.accountEmail else p.remove(K.account)
            p[K.driver] = s.driverName
            p[K.company] = s.companyName
            p[K.vehicle] = s.vehicleName
            p[K.plate] = s.vehiclePlate
            if (s.consumptionL100 != null) p[K.consumption] = s.consumptionL100 else p.remove(K.consumption)
            if (s.fuelPricePerL != null) p[K.fuelPrice] = s.fuelPricePerL else p.remove(K.fuelPrice)
            if (s.capacityParcels != null) p[K.capacity] = s.capacityParcels else p.remove(K.capacity)
            p[K.capacityEnabled] = s.capacityEnabled
            if (s.hourlyCost != null) p[K.hourly] = s.hourlyCost else p.remove(K.hourly)
            p[K.keepPhotos] = s.keepScanPhotos
            p[K.retention] = s.retentionDays
            p[K.proofLocation] = s.recordProofLocation
            p[K.quickDelivery] = s.quickDelivery
            p[K.lastSeen] = s.lastSeenVersionCode
        }
    }

    suspend fun clear() { context.dataStore.edit { it.clear() } }
}
