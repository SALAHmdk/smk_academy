package com.smktech.livareo.data.remote

import android.content.Context
import android.location.Address
import android.os.Build
import com.smktech.livareo.domain.model.LatLng
import com.smktech.livareo.domain.parsing.AddressNormalizer
import kotlinx.coroutines.suspendCancellableCoroutine
import kotlinx.coroutines.withTimeoutOrNull
import java.io.IOException
import java.util.Locale
import kotlin.coroutines.resume
import android.location.Geocoder as AndroidGeocoder

/**
 * Géocodeur intégré au téléphone (`android.location.Geocoder`). Sur les appareils dotés des
 * services Google, il interroge le service de géocodage de Google : très bonne couverture
 * (adresses récentes, lieux-dits, entreprises), sans clé d'API ni coût pour SMKTECH.
 * Absent sur certains appareils (sans Play Store) : il est alors simplement ignoré.
 * Il ne fournit pas de score : on le déduit du niveau de détail et du numéro trouvé.
 */
class SystemGeocoder(private val context: Context) : Geocoder {
    override val name = "Google (téléphone)"

    private val available: Boolean get() = AndroidGeocoder.isPresent()

    override suspend fun search(query: String, near: LatLng?, limit: Int): List<GeocodeCandidate> {
        if (!available) return emptyList()
        val geocoder = AndroidGeocoder(context, Locale.FRANCE)
        // Recherche d'abord autour de la position (environ 60 km), puis sans limite.
        val box = near?.let { doubleArrayOf(it.lat - 0.6, it.lng - 0.8, it.lat + 0.6, it.lng + 0.8) }
        val first = if (box != null) lookup(geocoder, query, limit, box) else emptyList()
        val addresses = first.ifEmpty { lookup(geocoder, query, limit, null) }
        val requested = AddressNormalizer.requestedNumber(query)
        return addresses.mapNotNull { toCandidate(it, requested) }
    }

    override suspend fun reverse(point: LatLng): GeocodeCandidate? {
        if (!available) return null
        val geocoder = AndroidGeocoder(context, Locale.FRANCE)
        val list = withTimeoutOrNull(8_000) {
            if (Build.VERSION.SDK_INT >= 33) {
                suspendCancellableCoroutine { cont ->
                    geocoder.getFromLocation(point.lat, point.lng, 1, object : AndroidGeocoder.GeocodeListener {
                        override fun onGeocode(addresses: MutableList<Address>) { if (cont.isActive) cont.resume(addresses.toList()) }
                        override fun onError(errorMessage: String?) { if (cont.isActive) cont.resume(emptyList()) }
                    })
                }
            } else {
                @Suppress("DEPRECATION")
                runCatching { geocoder.getFromLocation(point.lat, point.lng, 1) }.getOrNull().orEmpty()
            }
        }.orEmpty()
        return list.firstOrNull()?.let { toCandidate(it, null) }
    }

    private suspend fun lookup(geocoder: AndroidGeocoder, query: String, limit: Int, box: DoubleArray?): List<Address> {
        var failure: String? = null
        val result = withTimeoutOrNull(8_000) {
            if (Build.VERSION.SDK_INT >= 33) {
                suspendCancellableCoroutine { cont ->
                    val listener = object : AndroidGeocoder.GeocodeListener {
                        override fun onGeocode(addresses: MutableList<Address>) { if (cont.isActive) cont.resume(addresses.toList()) }
                        override fun onError(errorMessage: String?) { failure = errorMessage ?: "erreur"; if (cont.isActive) cont.resume(emptyList()) }
                    }
                    if (box != null) geocoder.getFromLocationName(query, limit, box[0], box[1], box[2], box[3], listener)
                    else geocoder.getFromLocationName(query, limit, listener)
                }
            } else {
                @Suppress("DEPRECATION")
                try {
                    if (box != null) geocoder.getFromLocationName(query, limit, box[0], box[1], box[2], box[3]).orEmpty()
                    else geocoder.getFromLocationName(query, limit).orEmpty()
                } catch (e: IOException) {
                    failure = e.message ?: "erreur réseau"; emptyList()
                }
            }
        }
        if (result == null || (result.isEmpty() && failure != null)) throw IOException("Géocodeur du téléphone indisponible : ${failure ?: "délai dépassé"}")
        return result
    }

    companion object {
        /** Conversion d'une [Address] Android ; score déduit faute de score fourni. */
        fun toCandidate(a: Address, requestedNumber: String?): GeocodeCandidate? {
            if (!a.hasLatitude() || !a.hasLongitude()) return null
            val number = a.subThoroughfare?.trim()?.takeIf { it.isNotEmpty() }
            val street = a.thoroughfare?.trim()?.takeIf { it.isNotEmpty() }
            val city = a.locality ?: a.subAdminArea
            val type = when {
                number != null && street != null -> "housenumber"
                street != null -> "street"
                a.featureName != null && a.featureName != city && a.featureName != a.postalCode -> "poi"
                else -> "municipality"
            }
            val normalized = number?.lowercase()?.replace(Regex("\\s+"), " ")
            val score = when (type) {
                "housenumber" -> if (requestedNumber == null || normalized == requestedNumber) 0.85 else 0.7
                "poi" -> 0.7
                "street" -> 0.6
                else -> 0.45
            }
            val label = a.getAddressLine(0)?.takeIf { it.isNotBlank() }
                ?: listOfNotNull(listOfNotNull(number, street).joinToString(" ").ifBlank { null }, listOfNotNull(a.postalCode, city).joinToString(" ").ifBlank { null })
                    .joinToString(", ")
            if (label.isBlank()) return null
            return GeocodeCandidate(label, number, street, a.postalCode, city, a.latitude, a.longitude, score, type, "Google (téléphone)")
        }
    }
}
