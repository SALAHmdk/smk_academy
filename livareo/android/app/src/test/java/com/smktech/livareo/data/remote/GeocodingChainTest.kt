package com.smktech.livareo.data.remote

import com.google.common.truth.Truth.assertThat
import com.smktech.livareo.domain.model.GeocodeQuality
import com.smktech.livareo.domain.model.LatLng
import com.smktech.livareo.domain.parsing.AddressNormalizer
import kotlinx.coroutines.runBlocking
import kotlinx.serialization.json.Json
import org.junit.Assert.assertThrows
import org.junit.Test
import java.io.IOException

class AddressNormalizerTest {
    @Test fun removesComplementsCedexPhoneAndCountry() {
        val v = AddressNormalizer.variants("Bât. B, 3e étage, appt 12\n12 bis av. Jean Jaurès 69007 Lyon CEDEX 07, France 06 12 34 56 78")
        assertThat(v.first()).contains("Bât")
        assertThat(v).contains("12 bis avenue Jean Jaurès 69007 Lyon")
        assertThat(v.last()).isEqualTo("avenue Jean Jaurès 69007 Lyon")
        assertThat(v.drop(1).none { it.contains("étage") || it.contains("CEDEX") || it.contains("06 12") }).isTrue()
    }

    @Test fun keepsStreetNamesThatLookLikeComplements() {
        // « Porte », « Logis », « Bal » dans un nom de voie ne doivent pas être supprimés.
        assertThat(AddressNormalizer.stripNoise("4 avenue de la Porte de Clichy 75017 Paris")).isEqualTo("4 avenue de la Porte de Clichy 75017 Paris")
        assertThat(AddressNormalizer.stripNoise("8 rue des Logis 44000 Nantes")).isEqualTo("8 rue des Logis 44000 Nantes")
        assertThat(AddressNormalizer.stripNoise("8 rue du Bal 44000 Nantes")).isEqualTo("8 rue du Bal 44000 Nantes")
    }

    @Test fun dropsResidenceLineBeforeNumberedLine() {
        assertThat(AddressNormalizer.stripNoise("Résidence Les Lilas, 5 rue Pasteur, 31000 Toulouse")).isEqualTo("5 rue Pasteur, 31000 Toulouse")
    }

    @Test fun expandsAbbreviations() {
        assertThat(AddressNormalizer.expandAbbreviations("3 bd St Michel")).isEqualTo("3 boulevard saint Michel")
        assertThat(AddressNormalizer.expandAbbreviations("7 r. du Gal Leclerc")).isEqualTo("7 rue du général Leclerc")
    }

    @Test fun numberAndPostcode() {
        assertThat(AddressNormalizer.requestedNumber("12 bis rue X")).isEqualTo("12 bis")
        assertThat(AddressNormalizer.requestedNumber("1 avenue Foch")).isEqualTo("1")
        assertThat(AddressNormalizer.postcode("5 rue Pasteur, 31000 Toulouse")).isEqualTo("31000")
    }
}

class GeocodingChainTest {
    private val json = Json { ignoreUnknownKeys = true }

    private class MemoryCache : GeocodeCache {
        val map = mutableMapOf<String, String>()
        override suspend fun get(key: String, minDate: Long) = map[key]
        override suspend fun put(key: String, value: String) { map[key] = value }
    }

    private class Fake(
        override val name: String,
        override val thorough: Boolean = false,
        override val international: Boolean = true,
        val answer: (String) -> List<GeocodeCandidate>,
    ) : Geocoder {
        val queries = mutableListOf<String>()
        override suspend fun search(query: String, near: LatLng?, limit: Int): List<GeocodeCandidate> { queries += query; return answer(query) }
        override suspend fun reverse(point: LatLng): GeocodeCandidate? = null
    }

    private fun cand(provider: String, number: String?, score: Double, lat: Double = 45.75, lng: Double = 4.84, postcode: String = "69007") =
        GeocodeCandidate("${number ?: ""} avenue Jean Jaurès $postcode Lyon".trim(), number, "Avenue Jean Jaurès", postcode, "Lyon", lat, lng, score,
            if (number != null) "housenumber" else "street", provider)

    @Test fun fallsBackToNextProviderWhenFirstFindsNothing() = runBlocking {
        val ign = Fake("IGN", thorough = true, international = false) { emptyList() }
        val phone = Fake("Téléphone") { listOf(cand("Téléphone", "12", 0.85)) }
        val photon = Fake("Photon") { error("ne doit pas être appelé") }
        val svc = GeocodingService(listOf(ign, phone, photon), MemoryCache(), json)
        val r = svc.verify("12 av Jean Jaurès 69007 Lyon")
        assertThat(r.quality).isEqualTo(GeocodeQuality.VALIDATED)
        assertThat(r.confident!!.provider).isEqualTo("Téléphone")
        assertThat(ign.queries.size).isAtLeast(2) // plusieurs variantes essayées auprès de l'IGN
        assertThat(photon.queries).isEmpty()      // arrêt dès qu'un résultat sûr est trouvé
    }

    @Test fun networkErrorOnOneProviderDoesNotStopTheChain() = runBlocking {
        val ign = Fake("IGN", thorough = true) { throw IOException("hors ligne") }
        val photon = Fake("Photon") { listOf(cand("Photon", "12", 0.8)) }
        val svc = GeocodingService(listOf(ign, photon), MemoryCache(), json)
        assertThat(svc.search("12 avenue Jean Jaurès Lyon")).hasSize(1)
        assertThat(ign.queries).hasSize(1) // fournisseur injoignable : pas d'autres variantes
    }

    @Test fun allProvidersOfflineThrowsAndEmptyResultIsNotCached() = runBlocking {
        val cache = MemoryCache()
        val svc = GeocodingService(listOf(Fake("A") { throw IOException("x") }), cache, json)
        assertThrows(IOException::class.java) { runBlocking { svc.search("12 rue Inconnue") } }
        val empty = GeocodingService(listOf(Fake("B") { emptyList() }), cache, json)
        assertThat(empty.search("12 rue Inconnue")).isEmpty()
        assertThat(cache.map).isEmpty()
    }

    @Test fun agreementBetweenProvidersRaisesConfidence() {
        val merged = GeocodingService.merge("12 avenue Jean Jaurès", listOf(
            cand("IGN", "12", 0.75), cand("Téléphone", "12", 0.7, lat = 45.7501),
        ))
        assertThat(merged).hasSize(1)
        assertThat(merged[0].score).isWithin(1e-9).of(0.85)
        assertThat(merged[0].provider).isEqualTo("IGN + Téléphone")
    }

    @Test fun requestedNumberAndPostcodeRankFirst() {
        val merged = GeocodingService.merge("12 avenue Jean Jaurès 69007 Lyon", listOf(
            cand("A", null, 0.95), cand("B", "12", 0.82, lat = 48.0, postcode = "75019"), cand("C", "12", 0.81, lat = 45.0),
        ))
        assertThat(merged.map { it.provider }).containsExactly("C", "B", "A").inOrder()
    }

    @Test fun cachedResultIsReused() = runBlocking {
        val ign = Fake("IGN", thorough = true) { listOf(cand("IGN", "12", 0.9)) }
        val svc = GeocodingService(listOf(ign), MemoryCache(), json)
        svc.search("12 avenue Jean Jaurès Lyon"); svc.search("12 avenue Jean Jaurès Lyon")
        assertThat(ign.queries).hasSize(1)
    }
}
