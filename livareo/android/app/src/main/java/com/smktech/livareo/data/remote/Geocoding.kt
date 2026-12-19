package com.smktech.livareo.data.remote

import com.smktech.livareo.data.db.CacheDao
import com.smktech.livareo.data.db.GeocodeCacheEntity
import com.smktech.livareo.domain.model.GeocodeQuality
import com.smktech.livareo.domain.model.LatLng
import com.smktech.livareo.domain.parsing.AddressNormalizer
import com.smktech.livareo.domain.parsing.FrenchText
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import kotlinx.serialization.Serializable
import kotlinx.serialization.json.Json
import kotlinx.serialization.json.JsonElement
import kotlinx.serialization.json.JsonObject
import kotlinx.serialization.json.double
import kotlinx.serialization.json.doubleOrNull
import kotlinx.serialization.json.jsonArray
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.jsonPrimitive
import okhttp3.HttpUrl.Companion.toHttpUrl
import okhttp3.OkHttpClient
import okhttp3.Request
import java.io.IOException
import java.util.concurrent.TimeUnit

@Serializable
data class GeocodeCandidate(
    val label: String,
    val houseNumber: String? = null,
    val street: String? = null,
    val postcode: String? = null,
    val city: String? = null,
    val lat: Double,
    val lng: Double,
    val score: Double,
    /** housenumber, street, locality, municipality… */
    val type: String,
    val provider: String,
    /** Identifiant Google Places (suggestion Google Maps). */
    val placeId: String? = null,
    /** Nom principal affiché (enseigne, entreprise ou voie) et ligne secondaire, comme dans Google Maps. */
    val title: String? = null,
    val subtitle: String? = null,
    /** Distance depuis la position du livreur, si connue. */
    val distanceMeters: Int? = null,
    /** Faux pour une suggestion dont la position reste à demander (détail Google Places). */
    val resolved: Boolean = true,
)

/** Verdict sur une recherche : jamais de correction silencieuse d'une adresse ambiguë. */
data class GeocodeVerdict(
    val candidates: List<GeocodeCandidate>,
    /** Candidat utilisable sans confirmation (adresse unique, numéro vérifié, score élevé). */
    val confident: GeocodeCandidate?,
    val ambiguous: Boolean,
    val numberVerified: Boolean,
    val message: String?,
) {
    val quality: GeocodeQuality
        get() = when {
            confident != null -> GeocodeQuality.VALIDATED
            candidates.isEmpty() -> GeocodeQuality.FAILED
            else -> GeocodeQuality.APPROXIMATE
        }
}

interface Geocoder {
    val name: String
    /** Couvre d'autres pays que la France. */
    val international: Boolean get() = true
    /** Peut recevoir toutes les variantes d'une saisie (service public sans quota strict). */
    val thorough: Boolean get() = false
    suspend fun search(query: String, near: LatLng? = null, limit: Int = 6): List<GeocodeCandidate>
    suspend fun reverse(point: LatLng): GeocodeCandidate?
}

/**
 * Géoplateforme IGN (https://data.geopf.fr/geocodage/) : service officiel des adresses
 * françaises (Base Adresse Nationale), remplaçant des anciens points d'accès api-adresse.data.gouv.fr.
 * Licence Ouverte Etalab 2.0 ; mise en cache autorisée.
 */
class IgnGeocoder(
    private val client: OkHttpClient,
    private val baseUrl: String,
    private val json: Json,
    /** « address » (Base Adresse Nationale) ou « poi » (lieux nommés : commerces, zones d'activité, mairies…). */
    private val index: String = "address",
) : Geocoder {
    override val name = if (index == "poi") "IGN (lieux)" else "IGN Géoplateforme"
    override val international = false
    override val thorough = index == "address"

    override suspend fun search(query: String, near: LatLng?, limit: Int): List<GeocodeCandidate> {
        val url = baseUrl.toHttpUrl().newBuilder().addPathSegment("search")
            .addQueryParameter("q", query.take(200))
            .addQueryParameter("limit", limit.toString())
            .addQueryParameter("index", index)
            // Une adresse complète (avec code postal ou ville) se cherche sans autocomplétion : résultats plus justes.
            .addQueryParameter("autocomplete", if (looksComplete(query)) "0" else "1")
            .apply { near?.let { addQueryParameter("lat", it.lat.toString()); addQueryParameter("lon", it.lng.toString()) } }
            .build()
        return parseFeatures(get(client, url.toString()), name, json)
    }

    override suspend fun reverse(point: LatLng): GeocodeCandidate? {
        val url = baseUrl.toHttpUrl().newBuilder().addPathSegment("reverse")
            .addQueryParameter("lat", point.lat.toString()).addQueryParameter("lon", point.lng.toString())
            .addQueryParameter("index", "address").addQueryParameter("limit", "1").build()
        return parseFeatures(get(client, url.toString()), name, json).firstOrNull()
    }

    companion object {
        fun looksComplete(query: String): Boolean =
            Regex("\\b\\d{5}\\b").containsMatchIn(query) || query.contains(',') || query.trim().split(Regex("\\s+")).size >= 5

        fun parseFeatures(body: String, provider: String, json: Json): List<GeocodeCandidate> {
            val root = json.parseToJsonElement(body).jsonObject
            return root["features"]?.jsonArray.orEmpty().mapNotNull { f ->
                val o = f.jsonObject
                val coords = o["geometry"]?.jsonObject?.get("coordinates")?.jsonArray ?: return@mapNotNull null
                val p = o["properties"]?.jsonObject ?: return@mapNotNull null
                GeocodeCandidate(
                    label = p.str("label")
                        ?: listOfNotNull(p.str("name") ?: p.jsonArrayFirst("name"), p.str("city") ?: p.jsonArrayFirst("city"))
                            .joinToString(", ").ifBlank { null }
                        ?: return@mapNotNull null,
                    houseNumber = p.str("housenumber"),
                    street = p.str("street") ?: p.str("name").takeIf { p.str("type") == "street" },
                    postcode = p.str("postcode") ?: p.jsonArrayFirst("postcode"),
                    city = p.str("city") ?: p.jsonArrayFirst("city"),
                    lat = coords[1].jsonPrimitive.double,
                    lng = coords[0].jsonPrimitive.double,
                    score = p["score"]?.jsonPrimitive?.doubleOrNull ?: 0.0,
                    type = p.str("type") ?: if (p.containsKey("toponym") || p.containsKey("category")) "poi" else "unknown",
                    provider = provider,
                )
            }
        }
    }
}

/** Fournisseur international optionnel : Photon (données OpenStreetMap). Usage modéré. */
class PhotonGeocoder(private val client: OkHttpClient, private val json: Json) : Geocoder {
    override val name = "Photon (OpenStreetMap)"
    override suspend fun search(query: String, near: LatLng?, limit: Int): List<GeocodeCandidate> {
        val url = "https://photon.komoot.io/api/".toHttpUrl().newBuilder()
            .addQueryParameter("q", query.take(200)).addQueryParameter("limit", limit.toString()).addQueryParameter("lang", "fr")
            .apply { near?.let { addQueryParameter("lat", it.lat.toString()); addQueryParameter("lon", it.lng.toString()) } }
            .build()
        return parse(get(client, url.toString()))
    }

    override suspend fun reverse(point: LatLng): GeocodeCandidate? {
        val url = "https://photon.komoot.io/reverse".toHttpUrl().newBuilder()
            .addQueryParameter("lat", point.lat.toString()).addQueryParameter("lon", point.lng.toString()).build()
        return parse(get(client, url.toString())).firstOrNull()
    }

    private fun parse(body: String): List<GeocodeCandidate> =
        json.parseToJsonElement(body).jsonObject["features"]?.jsonArray.orEmpty().mapNotNull { f ->
            val o = f.jsonObject
            val c = o["geometry"]?.jsonObject?.get("coordinates")?.jsonArray ?: return@mapNotNull null
            val p = o["properties"]?.jsonObject ?: return@mapNotNull null
            val number = p.str("housenumber")
            val street = p.str("street") ?: p.str("name")
            val label = listOfNotNull(listOfNotNull(number, street).joinToString(" ").ifBlank { null }, p.str("postcode"), p.str("city"), p.str("country")).joinToString(", ")
            GeocodeCandidate(label, number, street, p.str("postcode"), p.str("city"), c[1].jsonPrimitive.double, c[0].jsonPrimitive.double,
                if (number != null) 0.8 else 0.5, if (number != null) "housenumber" else "street", name)
        }
}

private fun JsonObject.jsonArrayFirst(key: String): String? =
    runCatching { this[key]?.jsonArray?.firstOrNull()?.jsonPrimitive?.content }.getOrNull()?.takeIf { it.isNotBlank() }

private fun JsonObject.str(key: String): String? = (this[key] as? JsonElement)?.let {
    runCatching { it.jsonPrimitive.content }.getOrNull()?.takeIf { s -> s.isNotBlank() && s != "null" }
}

internal fun get(client: OkHttpClient, url: String): String {
    val req = Request.Builder().url(url).header("Accept", "application/json").build()
    client.newCall(req).execute().use { r ->
        if (!r.isSuccessful) throw IOException("HTTP ${r.code}")
        return r.body?.string() ?: throw IOException("Réponse vide")
    }
}

/** Lecture et écriture du cache de géocodage (adaptateur de [CacheDao], remplaçable en test). */
interface GeocodeCache {
    suspend fun get(key: String, minDate: Long): String?
    suspend fun put(key: String, value: String)
}

fun CacheDao.asGeocodeCache(): GeocodeCache = object : GeocodeCache {
    override suspend fun get(key: String, minDate: Long) = geocode(key, minDate)?.json
    override suspend fun put(key: String, value: String) = putGeocode(GeocodeCacheEntity(key, value))
}

/**
 * Service de géocodage multi-fournisseurs avec cache local et règles de confirmation.
 *
 * Chaque saisie est essayée sous plusieurs formes ([AddressNormalizer.variants]) auprès de
 * fournisseurs successifs, jusqu'à obtenir un résultat sûr :
 * 1. IGN Géoplateforme (Base Adresse Nationale, référence pour la France) ;
 * 2. géocodeur du téléphone (service Google sur les appareils dotés du Play Store, sans clé) ;
 * 3. Photon / OpenStreetMap ;
 * 4. lieux nommés IGN (commerces, entreprises, zones d'activité).
 * Les réponses sont fusionnées : deux fournisseurs qui donnent le même point renforcent la confiance.
 * Un échec de réseau sur un fournisseur n'interrompt pas les suivants, et un résultat vide
 * n'est jamais mis en cache.
 */
class GeocodingService(
    private val providers: List<Geocoder>,
    private val cache: GeocodeCache,
    private val json: Json,
    private val clock: () -> Long = System::currentTimeMillis,
) {
    private val cacheTtlMs = TimeUnit.DAYS.toMillis(30)

    /** Fournisseurs essayés à l'étranger : ceux qui ne se limitent pas à la France. */
    private val internationalProviders get() = providers.filter { it.international }

    suspend fun search(query: String, near: LatLng? = null, useInternational: Boolean = false, exclude: Set<String> = emptySet()): List<GeocodeCandidate> {
        val q = AddressNormalizer.tidy(query)
        if (q.length < 3) return emptyList()
        val key = "v3|${if (useInternational) "intl" else "fr"}|${exclude.sorted().joinToString(",")}|${FrenchText.canonical(q)}"
        cache.get(key, clock() - cacheTtlMs)?.let { cached ->
            runCatching { json.decodeFromString<List<GeocodeCandidate>>(cached) }.getOrNull()?.takeIf { it.isNotEmpty() }?.let { return it }
        }
        val chain = (if (useInternational) internationalProviders else providers).filter { it.name !in exclude }
        val variants = AddressNormalizer.variants(q)
        val collected = mutableListOf<GeocodeCandidate>()
        var attempts = 0
        var failures = 0
        outer@ for (provider in chain) {
            // L'IGN accepte toutes les variantes ; les services tiers ne reçoivent que les deux plus fidèles (usage modéré).
            val tries = if (provider.thorough) variants else variants.take(2)
            for (v in tries) {
                attempts++
                val found = try {
                    withContext(Dispatchers.IO) { provider.search(v, near) }
                } catch (e: kotlinx.coroutines.CancellationException) {
                    throw e
                } catch (e: Exception) {
                    failures++
                    break // ce fournisseur est injoignable : inutile d'essayer ses autres variantes
                }
                collected += found
                if (isSatisfying(q, collected)) break@outer
                if (found.isNotEmpty() && v != variants.last()) break // résultat partiel : on passe au fournisseur suivant
            }
        }
        val merged = merge(q, collected)
        if (merged.isEmpty() && attempts > 0 && failures == attempts) throw IOException("Aucun service de géocodage joignable")
        if (merged.isNotEmpty()) cache.put(key, json.encodeToString(merged))
        return merged
    }

    suspend fun reverse(point: LatLng): GeocodeCandidate? {
        for (p in providers) {
            val r = runCatching { withContext(Dispatchers.IO) { p.reverse(point) } }.getOrNull()
            if (r != null) return r
        }
        return null
    }

    suspend fun verify(query: String, near: LatLng? = null, useInternational: Boolean = false): GeocodeVerdict =
        evaluate(query, search(query, near, useInternational))

    companion object {
        /** Un résultat suffit quand le numéro demandé est trouvé avec un bon score (ou, sans numéro, un bon score). */
        fun isSatisfying(query: String, candidates: List<GeocodeCandidate>): Boolean {
            val number = AddressNormalizer.requestedNumber(query)
            return candidates.any { c ->
                c.score >= 0.8 && coverage(query, c) >= 1.0 && (number == null || (c.type == "housenumber" && normalizeNumber(c.houseNumber) == number))
            }
        }

        private val STOP_WORDS = setOf(
            "de", "du", "des", "la", "le", "les", "l", "d", "et", "a", "au", "aux", "en", "sur", "sous", "france",
            "st", "ste", "saint", "sainte", "bis", "ter", "cedex", "rue", "avenue", "av", "boulevard", "bd", "chemin", "route", "place", "allee", "impasse", "quai", "cours", "square",
        )

        private fun words(text: String): List<String> =
            FrenchText.canonical(text).split(Regex("[^a-z0-9]+")).filter { it.isNotEmpty() }

        /**
         * Part des mots distinctifs de la saisie retrouvés dans le candidat (1,0 = tous).
         * Un mot comme « dbs » absent de toutes les réponses signale un nom d'entreprise que la
         * source ne connaît pas : le candidat « Créteil » seul ne doit alors ni suffire ni passer en tête.
         * Le dernier mot peut être incomplet (saisie en cours) ; une faute d'une lettre est tolérée.
         */
        fun coverage(query: String, c: GeocodeCandidate): Double {
            val q = words(AddressNormalizer.stripNoise(query)).filter { it.length >= 2 && it !in STOP_WORDS && !it[0].isDigit() }
            if (q.isEmpty()) return 1.0
            val label = words(listOfNotNull(c.label, c.title, c.subtitle, c.street, c.city).joinToString(" ")).toSet()
            val hit = q.withIndex().count { (i, w) ->
                label.any { l ->
                    l == w || (i == q.lastIndex && w.length >= 3 && l.startsWith(w)) ||
                        (w.length >= 5 && l.length >= 5 && oneEditApart(w, l))
                }
            }
            return hit.toDouble() / q.size
        }

        private fun oneEditApart(a: String, b: String): Boolean {
            if (kotlin.math.abs(a.length - b.length) > 1) return false
            var i = 0; var j = 0; var edits = 0
            while (i < a.length && j < b.length) {
                if (a[i] == b[j]) { i++; j++; continue }
                if (++edits > 1) return false
                when { a.length > b.length -> i++; a.length < b.length -> j++; else -> { i++; j++ } }
            }
            return edits + (a.length - i) + (b.length - j) <= 1
        }

        private fun normalizeNumber(n: String?) = n?.lowercase()?.replace(Regex("\\s+"), " ")?.trim()

        /**
         * Fusion : les candidats distants de moins de 40 m et de même numéro sont regroupés ; un
         * accord entre fournisseurs différents augmente le score (+0,1, plafonné à 1). Classement :
         * numéro demandé trouvé, puis code postal identique, puis score.
         */
        fun merge(query: String, candidates: List<GeocodeCandidate>): List<GeocodeCandidate> {
            val number = AddressNormalizer.requestedNumber(query)
            val postcode = AddressNormalizer.postcode(query)
            val groups = mutableListOf<MutableList<GeocodeCandidate>>()
            for (c in candidates) {
                val g = groups.firstOrNull { g ->
                    val h = g.first()
                    normalizeNumber(h.houseNumber) == normalizeNumber(c.houseNumber) &&
                        com.smktech.livareo.domain.optimization.haversineMeters(LatLng(h.lat, h.lng), LatLng(c.lat, c.lng)) < 40.0
                }
                if (g != null) g += c else groups += mutableListOf(c)
            }
            return groups.map { g ->
                val best = g.maxBy { it.score }
                val agreeing = g.map { it.provider }.distinct().size
                if (agreeing > 1) best.copy(score = (best.score + 0.1).coerceAtMost(1.0), provider = g.map { it.provider }.distinct().joinToString(" + ")) else best
            }.sortedWith(
                compareByDescending<GeocodeCandidate> { number != null && it.type == "housenumber" && normalizeNumber(it.houseNumber) == number }
                    .thenByDescending { coverage(query, it) }
                    .thenByDescending { postcode != null && it.postcode == postcode }
                    .thenByDescending { it.score },
            ).take(8)
        }

        /**
         * Règles : le meilleur candidat n'est retenu automatiquement que s'il est de type numéro,
         * avec le même numéro que la saisie, un score ≥ 0,8 et sans concurrent proche.
         */
        fun evaluate(query: String, candidates: List<GeocodeCandidate>): GeocodeVerdict {
            if (candidates.isEmpty()) return GeocodeVerdict(emptyList(), null, false, false, "Adresse introuvable : vérifiez l'orthographe ou placez le point sur la carte.")
            val top = candidates.first()
            val requestedNumber = AddressNormalizer.requestedNumber(query)
            val topNumber = normalizeNumber(top.houseNumber)
            val numberVerified = requestedNumber == null || (top.type == "housenumber" && topNumber == requestedNumber)
            val competitor = candidates.drop(1).firstOrNull {
                top.score - it.score < 0.05 && FrenchText.canonical(it.label) != FrenchText.canonical(top.label) &&
                    (it.postcode != top.postcode || it.street != top.street)
            }
            val ambiguous = competitor != null
            val confident = top.takeIf { numberVerified && !ambiguous && top.score >= 0.8 && (top.type == "housenumber" || requestedNumber == null) }
            val message = when {
                confident != null -> null
                ambiguous -> "Plusieurs adresses correspondent : choisissez la bonne."
                !numberVerified && requestedNumber != null -> "Le numéro $requestedNumber n'a pas été trouvé dans cette voie : confirmez ou corrigez."
                top.score < 0.8 -> "Correspondance incertaine : confirmez l'adresse proposée."
                else -> "Adresse incomplète : précisez le numéro ou la ville."
            }
            return GeocodeVerdict(candidates, confident, ambiguous, numberVerified, message)
        }
    }
}

fun defaultHttpClient(): OkHttpClient = OkHttpClient.Builder()
    .connectTimeout(10, TimeUnit.SECONDS)
    .readTimeout(30, TimeUnit.SECONDS)
    .retryOnConnectionFailure(true)
    .addInterceptor { chain ->
        chain.proceed(chain.request().newBuilder().header("User-Agent", "Livareo-Android/${com.smktech.livareo.BuildConfig.VERSION_NAME} (SMKTECH)").build())
    }
    .build()
