package com.smktech.livareo.data.remote

import android.content.Context
import android.content.pm.PackageManager
import android.os.Build
import android.security.keystore.KeyGenParameterSpec
import android.security.keystore.KeyProperties
import android.util.Base64
import com.smktech.livareo.BuildConfig
import com.smktech.livareo.domain.model.LatLng
import dagger.hilt.android.qualifiers.ApplicationContext
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.withContext
import kotlinx.serialization.json.Json
import kotlinx.serialization.json.JsonObject
import kotlinx.serialization.json.buildJsonObject
import kotlinx.serialization.json.contentOrNull
import kotlinx.serialization.json.double
import kotlinx.serialization.json.intOrNull
import kotlinx.serialization.json.jsonArray
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.jsonPrimitive
import kotlinx.serialization.json.put
import kotlinx.serialization.json.putJsonObject
import okhttp3.MediaType.Companion.toMediaType
import okhttp3.OkHttpClient
import okhttp3.Request
import okhttp3.RequestBody.Companion.toRequestBody
import java.io.IOException
import java.security.KeyStore
import java.security.MessageDigest
import java.util.UUID
import javax.crypto.Cipher
import javax.crypto.KeyGenerator
import javax.crypto.SecretKey
import javax.crypto.spec.GCMParameterSpec
import javax.inject.Inject
import javax.inject.Singleton

/**
 * Clé Google Places de l'utilisateur, chiffrée par une clé AES-256-GCM non exportable de
 * l'Android Keystore. Elle n'est jamais journalisée ni exportée. Une clé fournie à la
 * compilation (`livareo.placesApiKey`) sert de valeur par défaut.
 */
@Singleton
class PlacesKeyStore @Inject constructor(@ApplicationContext private val context: Context) {
    private val prefs = context.getSharedPreferences("livareo_places", Context.MODE_PRIVATE)
    private val alias = "livareo_places_key"
    private val _key = MutableStateFlow(load())
    val key: StateFlow<String?> = _key

    /** Clé saisie dans les réglages (et non celle de la compilation). */
    val isUserKey: Boolean get() = prefs.contains("value")

    private fun secret(): SecretKey {
        val ks = KeyStore.getInstance("AndroidKeyStore").apply { load(null) }
        (ks.getEntry(alias, null) as? KeyStore.SecretKeyEntry)?.let { return it.secretKey }
        val gen = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, "AndroidKeyStore")
        gen.init(
            KeyGenParameterSpec.Builder(alias, KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT)
                .setBlockModes(KeyProperties.BLOCK_MODE_GCM).setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
                .setKeySize(256).build(),
        )
        return gen.generateKey()
    }

    private fun load(): String? {
        val stored = runCatching {
            val iv = Base64.decode(prefs.getString("iv", null) ?: return@runCatching null, Base64.NO_WRAP)
            val data = Base64.decode(prefs.getString("value", null) ?: return@runCatching null, Base64.NO_WRAP)
            val cipher = Cipher.getInstance("AES/GCM/NoPadding").apply { init(Cipher.DECRYPT_MODE, secret(), GCMParameterSpec(128, iv)) }
            String(cipher.doFinal(data))
        }.getOrNull()
        return stored?.takeIf { it.isNotBlank() } ?: BuildConfig.PLACES_API_KEY.takeIf { it.isNotBlank() }
    }

    fun save(value: String) {
        val v = value.trim()
        if (v.isEmpty()) return clear()
        val cipher = Cipher.getInstance("AES/GCM/NoPadding").apply { init(Cipher.ENCRYPT_MODE, secret()) }
        val enc = cipher.doFinal(v.toByteArray())
        prefs.edit().putString("iv", Base64.encodeToString(cipher.iv, Base64.NO_WRAP))
            .putString("value", Base64.encodeToString(enc, Base64.NO_WRAP)).apply()
        _key.value = v
    }

    fun clear() {
        prefs.edit().clear().apply()
        _key.value = BuildConfig.PLACES_API_KEY.takeIf { it.isNotBlank() }
    }
}

/** Empreinte SHA-1 du certificat de signature, à déclarer dans la restriction « Applications Android » de la clé. */
fun signingCertSha1(context: Context): String? = runCatching {
    val pm = context.packageManager
    val sigs = if (Build.VERSION.SDK_INT >= 28) {
        pm.getPackageInfo(context.packageName, PackageManager.GET_SIGNING_CERTIFICATES).signingInfo?.apkContentsSigners
    } else {
        @Suppress("DEPRECATION")
        pm.getPackageInfo(context.packageName, PackageManager.GET_SIGNATURES).signatures
    }
    val cert = sigs?.firstOrNull()?.toByteArray() ?: return@runCatching null
    MessageDigest.getInstance("SHA-1").digest(cert).joinToString("") { "%02X".format(it) }
}.getOrNull()

/** Présentation « AA:BB:… » de l'empreinte, telle que la console Google Cloud l'affiche. */
fun String.withColons(): String = chunked(2).joinToString(":")

/**
 * Recherche de lieux Google (Places API « New ») : les mêmes suggestions que Google Maps
 * (commerces, entreprises, enseignes, adresses), avec la distance depuis votre position.
 *
 * Facturation Google : une saisie suivie d'un choix forme une « session » ; les requêtes
 * d'autocomplétion d'une session terminée par un détail de lieu ne sont pas facturées, et
 * seuls des champs « Essentials » (adresse, position) sont demandés au détail.
 * La clé est restreinte à l'application : les en-têtes X-Android-Package et X-Android-Cert
 * permettent à Google de vérifier que l'appel vient bien de Livaréo signée par SMKTECH.
 */
class GooglePlacesClient(
    private val client: OkHttpClient,
    private val json: Json,
    private val apiKey: () -> String?,
    private val androidPackage: String?,
    private val androidCertSha1: String?,
    private val baseUrl: String = "https://places.googleapis.com/v1",
) {
    val enabled: Boolean get() = !apiKey().isNullOrBlank()

    fun newSession(): String = UUID.randomUUID().toString()

    suspend fun autocomplete(input: String, near: LatLng?, session: String): List<GeocodeCandidate> = withContext(Dispatchers.IO) {
        val body = buildJsonObject {
            put("input", input.take(200))
            put("languageCode", "fr")
            put("regionCode", "fr")
            put("sessionToken", session)
            near?.let { p ->
                putJsonObject("locationBias") {
                    putJsonObject("circle") {
                        putJsonObject("center") { put("latitude", p.lat); put("longitude", p.lng) }
                        put("radius", 50_000.0)
                    }
                }
                putJsonObject("origin") { put("latitude", p.lat); put("longitude", p.lng) }
            }
        }
        val req = request("$baseUrl/places:autocomplete").post(body.toString().toRequestBody("application/json".toMediaType())).build()
        parseAutocomplete(execute(req), json)
    }

    /** Position et adresse détaillée du lieu choisi (termine la session de facturation). */
    suspend fun details(suggestion: GeocodeCandidate, session: String?): GeocodeCandidate = withContext(Dispatchers.IO) {
        val id = suggestion.placeId ?: throw IOException("Lieu sans identifiant")
        val url = buildString {
            append("$baseUrl/places/").append(id).append("?languageCode=fr&regionCode=fr")
            session?.let { append("&sessionToken=").append(it) }
        }
        val req = request(url).header("X-Goog-FieldMask", "formattedAddress,location,addressComponents,types").get().build()
        parseDetails(execute(req), suggestion, json)
    }

    private fun request(url: String): Request.Builder = Request.Builder().url(url)
        .header("X-Goog-Api-Key", apiKey() ?: throw IOException("Clé Google Places absente"))
        .apply {
            androidPackage?.let { header("X-Android-Package", it) }
            androidCertSha1?.let { header("X-Android-Cert", it) }
        }

    private fun execute(req: Request): String = client.newCall(req).execute().use { r ->
        val text = r.body?.string().orEmpty()
        if (!r.isSuccessful) throw IOException(explainError(r.code, text, json))
        text
    }

    companion object {
        fun parseAutocomplete(body: String, json: Json): List<GeocodeCandidate> =
            json.parseToJsonElement(body).jsonObject["suggestions"]?.jsonArray.orEmpty().mapNotNull { s ->
                val p = s.jsonObject["placePrediction"]?.jsonObject ?: return@mapNotNull null
                val id = p.str("placeId") ?: return@mapNotNull null
                val structured = p["structuredFormat"]?.jsonObject
                val main = structured?.get("mainText")?.jsonObject?.str("text")
                val secondary = structured?.get("secondaryText")?.jsonObject?.str("text")
                val full = p["text"]?.jsonObject?.str("text") ?: listOfNotNull(main, secondary).joinToString(", ")
                val types = p["types"]?.jsonArray?.mapNotNull { it.jsonPrimitive.contentOrNull }.orEmpty()
                GeocodeCandidate(
                    label = full, lat = 0.0, lng = 0.0, score = 0.95, type = typeOf(types), provider = PROVIDER,
                    placeId = id, title = main ?: full, subtitle = secondary,
                    distanceMeters = p["distanceMeters"]?.jsonPrimitive?.intOrNull, resolved = false,
                )
            }

        fun parseDetails(body: String, suggestion: GeocodeCandidate, json: Json): GeocodeCandidate {
            val o = json.parseToJsonElement(body).jsonObject
            val loc = o["location"]?.jsonObject ?: throw IOException("Position du lieu indisponible")
            val comps = o["addressComponents"]?.jsonArray.orEmpty().map { it.jsonObject }
            fun comp(type: String) = comps.firstOrNull { c -> c["types"]?.jsonArray?.any { it.jsonPrimitive.contentOrNull == type } == true }?.str("longText")
            val types = o["types"]?.jsonArray?.mapNotNull { it.jsonPrimitive.contentOrNull }.orEmpty()
            val address = o.str("formattedAddress")?.removeSuffix(", France")
            val title = suggestion.title
            // Pour une entreprise, le nom de l'enseigne précède l'adresse (comme dans Google Maps).
            val label = when {
                address == null -> suggestion.label
                title != null && !address.startsWith(title, ignoreCase = true) && typeOf(types) == "poi" -> "$title, $address"
                else -> address
            }
            return suggestion.copy(
                label = label,
                houseNumber = comp("street_number"),
                street = comp("route"),
                postcode = comp("postal_code"),
                city = comp("locality") ?: comp("postal_town") ?: comp("administrative_area_level_2"),
                lat = loc["latitude"]!!.jsonPrimitive.double,
                lng = loc["longitude"]!!.jsonPrimitive.double,
                type = if (types.isEmpty()) suggestion.type else typeOf(types),
                subtitle = address ?: suggestion.subtitle,
                resolved = true,
            )
        }

        /** Types Google → types Livaréo. */
        fun typeOf(types: List<String>): String = when {
            types.any { it == "street_address" || it == "premise" || it == "subpremise" } -> "housenumber"
            types.any { it == "route" } -> "street"
            types.any { it == "locality" || it == "postal_code" || it == "administrative_area_level_2" } -> "municipality"
            types.any { it == "sublocality" || it == "neighborhood" } -> "locality"
            else -> "poi"
        }

        /** Message clair pour les erreurs les plus fréquentes de configuration de la clé. */
        fun explainError(code: Int, body: String, json: Json): String {
            val o = runCatching { json.parseToJsonElement(body).jsonObject["error"]?.jsonObject }.getOrNull()
            val status = o?.str("status")
            val message = o?.str("message").orEmpty()
            val reason = runCatching { o?.get("details")?.jsonArray?.firstNotNullOfOrNull { it.jsonObject.str("reason") } }.getOrNull()
            return when {
                reason == "API_KEY_INVALID" -> "Clé Google Places invalide : vérifiez-la dans Réglages > Services cartographiques."
                reason == "SERVICE_DISABLED" || message.contains("has not been used", true) || message.contains("disabled", true) ->
                    "Google Places : activez « Places API (New) » dans la console Google Cloud de votre projet."
                reason == "API_KEY_ANDROID_APP_BLOCKED" || message.contains("Android client application", true) ->
                    "Google Places : la restriction de la clé ne correspond pas à l'application (identifiant ou empreinte SHA-1 affichés dans les réglages)."
                reason == "API_KEY_SERVICE_BLOCKED" -> "Google Places : la clé n'autorise pas « Places API (New) » (restriction d'API)."
                code == 429 || status == "RESOURCE_EXHAUSTED" -> "Google Places : quota atteint, réessayez plus tard."
                code == 403 && message.contains("billing", true) -> "Google Places : la facturation n'est pas activée sur le projet Google Cloud."
                else -> "Google Places : erreur $code${if (message.isNotBlank()) " ($message)" else ""}"
            }
        }

        const val PROVIDER = "Google Maps"
    }
}

/**
 * Google Places comme maillon de la chaîne de géocodage (imports, dictée, scans, validation) :
 * la meilleure suggestion est résolue en position. Inactif sans clé.
 */
class GooglePlacesGeocoder(private val places: GooglePlacesClient) : Geocoder {
    override val name = GooglePlacesClient.PROVIDER
    override suspend fun search(query: String, near: LatLng?, limit: Int): List<GeocodeCandidate> {
        if (!places.enabled) return emptyList()
        val session = places.newSession()
        val first = places.autocomplete(query, near, session).firstOrNull() ?: return emptyList()
        return listOf(places.details(first, session))
    }
    override suspend fun reverse(point: LatLng): GeocodeCandidate? = null
}

private fun JsonObject.str(key: String): String? =
    runCatching { this[key]?.jsonPrimitive?.contentOrNull }.getOrNull()?.takeIf { it.isNotBlank() }
