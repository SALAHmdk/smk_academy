package com.smktech.livareo.platform

import android.Manifest
import android.annotation.SuppressLint
import android.app.NotificationChannel
import android.app.NotificationManager
import android.content.ActivityNotFoundException
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.location.Location
import android.location.LocationListener
import android.location.LocationManager
import android.net.ConnectivityManager
import android.net.Network
import android.net.NetworkCapabilities
import android.net.Uri
import android.os.Build
import android.os.Bundle
import android.os.Looper
import android.os.VibrationEffect
import android.os.Vibrator
import android.os.VibratorManager
import android.speech.RecognitionListener
import android.speech.RecognizerIntent
import android.speech.SpeechRecognizer
import android.speech.tts.TextToSpeech
import androidx.core.app.NotificationCompat
import androidx.core.app.NotificationManagerCompat
import androidx.core.content.ContextCompat
import com.google.android.gms.common.ConnectionResult
import com.google.android.gms.common.GoogleApiAvailability
import com.google.android.gms.location.LocationCallback
import com.google.android.gms.location.LocationRequest
import com.google.android.gms.location.LocationResult
import com.google.android.gms.location.LocationServices
import com.google.android.gms.location.Priority
import com.smktech.livareo.R
import com.smktech.livareo.domain.model.LatLng
import dagger.hilt.android.qualifiers.ApplicationContext
import kotlinx.coroutines.channels.awaitClose
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.callbackFlow
import kotlinx.coroutines.flow.distinctUntilChanged
import kotlinx.coroutines.suspendCancellableCoroutine
import kotlinx.coroutines.withTimeoutOrNull
import java.util.Locale
import javax.inject.Inject
import javax.inject.Singleton
import kotlin.coroutines.resume

/**
 * Localisation : Fused Location Provider si Google Play Services est présent, sinon LocationManager.
 * Utilisée uniquement écran ouvert (départ GPS, mode livreur, preuve) : aucun suivi en arrière-plan.
 */
@Singleton
class LocationProvider @Inject constructor(@ApplicationContext private val context: Context) {
    fun hasPermission(): Boolean =
        ContextCompat.checkSelfPermission(context, Manifest.permission.ACCESS_FINE_LOCATION) == PackageManager.PERMISSION_GRANTED ||
            ContextCompat.checkSelfPermission(context, Manifest.permission.ACCESS_COARSE_LOCATION) == PackageManager.PERMISSION_GRANTED

    private val hasPlayServices: Boolean by lazy {
        GoogleApiAvailability.getInstance().isGooglePlayServicesAvailable(context) == ConnectionResult.SUCCESS
    }

    @SuppressLint("MissingPermission")
    suspend fun current(): LatLng? {
        if (!hasPermission()) return null
        return withTimeoutOrNull(12_000) {
            if (hasPlayServices) {
                suspendCancellableCoroutine { cont ->
                    LocationServices.getFusedLocationProviderClient(context)
                        .getCurrentLocation(Priority.PRIORITY_HIGH_ACCURACY, null)
                        .addOnSuccessListener { loc -> cont.resume(loc?.let { LatLng(it.latitude, it.longitude) }) }
                        .addOnFailureListener { cont.resume(null) }
                }
            } else lastKnownFallback()
        } ?: lastKnownFallback()
    }

    @SuppressLint("MissingPermission")
    private fun lastKnownFallback(): LatLng? {
        val lm = context.getSystemService(LocationManager::class.java) ?: return null
        return listOf(LocationManager.GPS_PROVIDER, LocationManager.NETWORK_PROVIDER, LocationManager.PASSIVE_PROVIDER)
            .filter { runCatching { lm.isProviderEnabled(it) }.getOrDefault(false) }
            .mapNotNull { runCatching { lm.getLastKnownLocation(it) }.getOrNull() }
            .maxByOrNull { it.time }?.let { LatLng(it.latitude, it.longitude) }
    }

    /** Mises à jour adaptatives (intervalle long à l'arrêt) tant que le flux est collecté. */
    @SuppressLint("MissingPermission")
    fun updates(intervalMs: Long = 10_000): Flow<Location> = callbackFlow {
        if (!hasPermission()) { close(); return@callbackFlow }
        if (hasPlayServices) {
            val client = LocationServices.getFusedLocationProviderClient(context)
            val req = LocationRequest.Builder(Priority.PRIORITY_BALANCED_POWER_ACCURACY, intervalMs)
                .setMinUpdateDistanceMeters(25f).setMinUpdateIntervalMillis(intervalMs / 2).build()
            val cb = object : LocationCallback() {
                override fun onLocationResult(r: LocationResult) { r.lastLocation?.let { trySend(it) } }
            }
            client.requestLocationUpdates(req, cb, Looper.getMainLooper())
            awaitClose { client.removeLocationUpdates(cb) }
        } else {
            val lm = context.getSystemService(LocationManager::class.java)
            val listener = object : LocationListener {
                override fun onLocationChanged(location: Location) { trySend(location) }
                @Deprecated("Deprecated in Java") override fun onStatusChanged(provider: String?, status: Int, extras: Bundle?) {}
            }
            runCatching { lm.requestLocationUpdates(LocationManager.GPS_PROVIDER, intervalMs, 25f, listener, Looper.getMainLooper()) }
            awaitClose { lm.removeUpdates(listener) }
        }
    }
}

/** Synthèse vocale Android (TextToSpeech), avec mode silencieux et vitesse réglable. */
@Singleton
class Speaker @Inject constructor(@ApplicationContext private val context: Context) : TextToSpeech.OnInitListener {
    private var tts: TextToSpeech? = null
    private var ready = false
    private val pending = mutableListOf<String>()
    var enabled = true
    var rate = 1.0f
    var locale: Locale = Locale.FRANCE

    private fun ensure() { if (tts == null) tts = TextToSpeech(context, this) }

    override fun onInit(status: Int) {
        ready = status == TextToSpeech.SUCCESS
        if (ready) {
            tts?.language = locale
            pending.forEach { speakNow(it) }
        }
        pending.clear()
    }

    fun speak(text: String) {
        if (!enabled || text.isBlank()) return
        ensure()
        if (ready) speakNow(text) else pending += text
    }

    private fun speakNow(text: String) {
        tts?.setSpeechRate(rate)
        tts?.language = locale
        tts?.speak(text, TextToSpeech.QUEUE_FLUSH, null, "livareo-${text.hashCode()}")
    }

    fun stop() { tts?.stop() }
    fun shutdown() { tts?.shutdown(); tts = null; ready = false }
}

sealed interface SpeechState {
    data object Idle : SpeechState
    data object Listening : SpeechState
    data class Partial(val text: String) : SpeechState
    data class Result(val text: String, val alternatives: List<String>) : SpeechState
    data class Error(val message: String) : SpeechState
}

/**
 * Dictée Android SpeechRecognizer, déclenchée uniquement par un appui (jamais d'écoute permanente,
 * aucun enregistrement audio conservé). Reconnaissance sur l'appareil privilégiée si disponible.
 */
class SpeechInput(private val context: Context) {
    private var recognizer: SpeechRecognizer? = null
    private val _state = MutableStateFlow<SpeechState>(SpeechState.Idle)
    val state: StateFlow<SpeechState> = _state

    val isAvailable: Boolean get() = SpeechRecognizer.isRecognitionAvailable(context)

    fun start(preferOffline: Boolean, language: String = "fr-FR") {
        stop()
        val onDevice = preferOffline && Build.VERSION.SDK_INT >= 31 && SpeechRecognizer.isOnDeviceRecognitionAvailable(context)
        recognizer = (if (onDevice) SpeechRecognizer.createOnDeviceSpeechRecognizer(context) else SpeechRecognizer.createSpeechRecognizer(context)).apply {
            setRecognitionListener(object : RecognitionListener {
                override fun onReadyForSpeech(params: Bundle?) { _state.value = SpeechState.Listening }
                override fun onBeginningOfSpeech() {}
                override fun onRmsChanged(rmsdB: Float) {}
                override fun onBufferReceived(buffer: ByteArray?) {}
                override fun onEndOfSpeech() {}
                override fun onError(error: Int) { _state.value = SpeechState.Error(errorText(error)) }
                override fun onResults(results: Bundle?) {
                    val list = results?.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION).orEmpty()
                    _state.value = if (list.isEmpty()) SpeechState.Error("Aucune parole reconnue.") else SpeechState.Result(list.first(), list.drop(1))
                }
                override fun onPartialResults(partialResults: Bundle?) {
                    partialResults?.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION)?.firstOrNull()?.let { _state.value = SpeechState.Partial(it) }
                }
                override fun onEvent(eventType: Int, params: Bundle?) {}
            })
        }
        val intent = Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH).apply {
            putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM)
            putExtra(RecognizerIntent.EXTRA_LANGUAGE, language)
            putExtra(RecognizerIntent.EXTRA_PARTIAL_RESULTS, true)
            putExtra(RecognizerIntent.EXTRA_MAX_RESULTS, 3)
            if (preferOffline) putExtra(RecognizerIntent.EXTRA_PREFER_OFFLINE, true)
        }
        _state.value = SpeechState.Listening
        recognizer?.startListening(intent)
    }

    fun stop() { recognizer?.destroy(); recognizer = null }
    fun reset() { _state.value = SpeechState.Idle }

    private fun errorText(code: Int) = when (code) {
        SpeechRecognizer.ERROR_NO_MATCH, SpeechRecognizer.ERROR_SPEECH_TIMEOUT -> "Je n'ai pas compris. Réessayez en parlant distinctement."
        SpeechRecognizer.ERROR_NETWORK, SpeechRecognizer.ERROR_NETWORK_TIMEOUT -> "Reconnaissance indisponible hors connexion sur cet appareil. Installez le pack de langue française hors ligne ou saisissez l'adresse."
        SpeechRecognizer.ERROR_INSUFFICIENT_PERMISSIONS -> "Autorisation du micro refusée."
        SpeechRecognizer.ERROR_AUDIO -> "Micro indisponible."
        else -> "Erreur de reconnaissance vocale ($code)."
    }
}

/** Retour haptique configurable. */
@Singleton
class Haptics @Inject constructor(@ApplicationContext private val context: Context) {
    var enabled = true
    fun tick(strong: Boolean = false) {
        if (!enabled) return
        val vib = if (Build.VERSION.SDK_INT >= 31) context.getSystemService(VibratorManager::class.java)?.defaultVibrator
        else @Suppress("DEPRECATION") context.getSystemService(Vibrator::class.java)
        vib?.vibrate(VibrationEffect.createOneShot(if (strong) 60 else 25, VibrationEffect.DEFAULT_AMPLITUDE))
    }
}

enum class NavApp(val label: String) { GOOGLE_MAPS("Google Maps"), WAZE("Waze"), OTHER("Autre application") }

/** Navigation externe vers l'arrêt (aucune navigation virage par virage intégrée dans la V1). */
object NavigationLauncher {
    fun intent(app: NavApp, target: LatLng?, address: String): Intent {
        val lat = target?.lat; val lng = target?.lng
        val q = Uri.encode(address)
        return when (app) {
            NavApp.GOOGLE_MAPS -> Intent(Intent.ACTION_VIEW, Uri.parse(if (lat != null) "google.navigation:q=$lat,$lng&mode=d" else "google.navigation:q=$q&mode=d"))
                .setPackage("com.google.android.apps.maps")
            NavApp.WAZE -> Intent(Intent.ACTION_VIEW, Uri.parse(if (lat != null) "https://waze.com/ul?ll=$lat,$lng&navigate=yes" else "https://waze.com/ul?q=$q&navigate=yes"))
            NavApp.OTHER -> Intent(Intent.ACTION_VIEW, Uri.parse(if (lat != null) "geo:$lat,$lng?q=$lat,$lng($q)" else "geo:0,0?q=$q"))
        }
    }

    /** Lance l'application ; si elle est absente, bascule sur la carte web ou le sélecteur geo:. */
    fun launch(context: Context, app: NavApp, target: LatLng?, address: String): Boolean {
        val primary = intent(app, target, address).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
        return try { context.startActivity(primary); true } catch (_: ActivityNotFoundException) {
            val fallback = if (app == NavApp.GOOGLE_MAPS) {
                Intent(Intent.ACTION_VIEW, Uri.parse("https://www.google.com/maps/dir/?api=1&destination=" +
                    (target?.let { "${it.lat},${it.lng}" } ?: Uri.encode(address)) + "&travelmode=driving"))
            } else intent(NavApp.OTHER, target, address)
            try { context.startActivity(fallback.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)); true } catch (_: ActivityNotFoundException) { false }
        }
    }

    /**
     * Ouvre les prochains arrêts dans Google Maps (jusqu'à 9 étapes + destination) : itinéraire
     * complet avec la circulation en temps réel. Départ : position actuelle.
     */
    fun routeUrl(points: List<Pair<LatLng?, String>>): String? {
        // Coordonnées arrondies à 6 décimales (environ 10 cm) : URL courte et lisible.
        fun f(x: Double) = java.math.BigDecimal(x).setScale(6, java.math.RoundingMode.HALF_UP).stripTrailingZeros().toPlainString()
        val pts = points.take(10).map { (p, a) -> p?.let { "${f(it.lat)},${f(it.lng)}" } ?: a }.filter { it.isNotBlank() }
        if (pts.isEmpty()) return null
        val sb = StringBuilder("https://www.google.com/maps/dir/?api=1&travelmode=driving&destination=").append(Uri.encode(pts.last()))
        if (pts.size > 1) sb.append("&waypoints=").append(Uri.encode(pts.dropLast(1).joinToString("|")))
        return sb.toString()
    }

    fun launchRoute(context: Context, points: List<Pair<LatLng?, String>>): Boolean {
        val url = routeUrl(points) ?: return false
        return runCatching { context.startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(url)).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)); true }.getOrDefault(false)
    }

    fun call(context: Context, phone: String) {
        runCatching { context.startActivity(Intent(Intent.ACTION_DIAL, Uri.parse("tel:" + phone.filter { it.isDigit() || it == '+' })).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)) }
    }
}

/** Notifications d'alerte (retard, échéance proche). */
@Singleton
class Notifier @Inject constructor(@ApplicationContext private val context: Context) {
    private val channel = "alerts"

    fun createChannels() {
        val nm = context.getSystemService(NotificationManager::class.java)
        nm.createNotificationChannel(
            NotificationChannel(channel, context.getString(R.string.notif_channel_alerts), NotificationManager.IMPORTANCE_HIGH)
                .apply { description = context.getString(R.string.notif_channel_alerts_desc) },
        )
    }

    @SuppressLint("MissingPermission")
    fun alert(id: Int, title: String, text: String) {
        if (Build.VERSION.SDK_INT >= 33 &&
            ContextCompat.checkSelfPermission(context, Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED
        ) return
        val n = NotificationCompat.Builder(context, channel)
            .setSmallIcon(R.drawable.ic_stat_livareo)
            .setContentTitle(title).setContentText(text)
            .setStyle(NotificationCompat.BigTextStyle().bigText(text))
            .setPriority(NotificationCompat.PRIORITY_HIGH)
            .setAutoCancel(true)
            .setContentIntent(
                android.app.PendingIntent.getActivity(
                    context, 0, context.packageManager.getLaunchIntentForPackage(context.packageName),
                    android.app.PendingIntent.FLAG_IMMUTABLE,
                ),
            )
            .build()
        NotificationManagerCompat.from(context).notify(id, n)
    }
}

/** État de la connexion réseau (pour l'interface hors ligne). */
@Singleton
class Connectivity @Inject constructor(@ApplicationContext private val context: Context) {
    val online: Flow<Boolean> = callbackFlow {
        val cm = context.getSystemService(ConnectivityManager::class.java)
        fun current() = cm.getNetworkCapabilities(cm.activeNetwork)?.hasCapability(NetworkCapabilities.NET_CAPABILITY_VALIDATED) == true
        trySend(current())
        val cb = object : ConnectivityManager.NetworkCallback() {
            override fun onAvailable(network: Network) { trySend(true) }
            override fun onLost(network: Network) { trySend(current()) }
            override fun onCapabilitiesChanged(network: Network, caps: NetworkCapabilities) {
                trySend(caps.hasCapability(NetworkCapabilities.NET_CAPABILITY_VALIDATED))
            }
        }
        cm.registerDefaultNetworkCallback(cb)
        awaitClose { cm.unregisterNetworkCallback(cb) }
    }.distinctUntilChanged()
}
