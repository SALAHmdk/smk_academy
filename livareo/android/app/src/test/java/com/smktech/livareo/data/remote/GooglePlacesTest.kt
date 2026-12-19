package com.smktech.livareo.data.remote

import com.google.common.truth.Truth.assertThat
import com.smktech.livareo.domain.model.LatLng
import kotlinx.coroutines.test.runTest
import kotlinx.serialization.json.Json
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.jsonPrimitive
import okhttp3.OkHttpClient
import okhttp3.mockwebserver.MockResponse
import okhttp3.mockwebserver.MockWebServer
import org.junit.After
import org.junit.Test

/**
 * Google Places (API « New ») contre un serveur simulé reproduisant le format des réponses de
 * Google : suggestions façon Google Maps, en-têtes de restriction Android, résolution en position,
 * messages d'erreur de configuration de la clé.
 */
class GooglePlacesTest {
    private val json = Json { ignoreUnknownKeys = true; encodeDefaults = true; explicitNulls = false }
    private val server = MockWebServer().apply { start() }
    private fun client(key: String? = "AIzaTEST") = GooglePlacesClient(
        OkHttpClient(), json, apiKey = { key }, androidPackage = "com.smktech.livareo", androidCertSha1 = "FC23C07C",
        baseUrl = server.url("/v1").toString().trimEnd('/'),
    )

    @After fun tearDown() = server.shutdown()

    private val autocomplete = """
        {"suggestions":[
          {"placePrediction":{"place":"places/ChIJdbs","placeId":"ChIJdbs",
            "text":{"text":"DBS - le drive du Groupe CGR, Avenue des Petites Haies, Créteil, France"},
            "structuredFormat":{"mainText":{"text":"DBS - le drive du Groupe CGR"},"secondaryText":{"text":"Avenue des Petites Haies, Créteil, France"}},
            "types":["hardware_store","store","point_of_interest","establishment"],"distanceMeters":9712}},
          {"placePrediction":{"placeId":"ChIJauto","text":{"text":"DBS Auto Export, La Queue-en-Brie, France"},
            "structuredFormat":{"mainText":{"text":"DBS Auto Export"},"secondaryText":{"text":"La Queue-en-Brie, France"}},
            "types":["car_dealer","establishment"],"distanceMeters":15020}}
        ]}
    """.trimIndent()

    private val details = """
        {"formattedAddress":"3B Av. des Petites Haies, 94000 Créteil, France",
         "location":{"latitude":48.7882687,"longitude":2.4378944},
         "types":["hardware_store","store","point_of_interest","establishment"],
         "addressComponents":[
           {"longText":"3B","shortText":"3B","types":["street_number"]},
           {"longText":"Avenue des Petites Haies","shortText":"Av. des Petites Haies","types":["route"]},
           {"longText":"Créteil","shortText":"Créteil","types":["locality","political"]},
           {"longText":"94000","shortText":"94000","types":["postal_code"]}]}
    """.trimIndent()

    @Test fun suggestionsLikeGoogleMapsWithDistanceAndAndroidHeaders() = runTest {
        server.enqueue(MockResponse().setBody(autocomplete))
        val r = client().autocomplete("dbs creteil", LatLng(48.80, 2.30), "session-1")
        assertThat(r.map { it.title }).containsExactly("DBS - le drive du Groupe CGR", "DBS Auto Export").inOrder()
        assertThat(r[0].subtitle).isEqualTo("Avenue des Petites Haies, Créteil, France")
        assertThat(r[0].distanceMeters).isEqualTo(9712)
        assertThat(r[0].type).isEqualTo("poi")
        assertThat(r[0].resolved).isFalse()

        val req = server.takeRequest()
        assertThat(req.path).isEqualTo("/v1/places:autocomplete")
        assertThat(req.getHeader("X-Goog-Api-Key")).isEqualTo("AIzaTEST")
        assertThat(req.getHeader("X-Android-Package")).isEqualTo("com.smktech.livareo")
        assertThat(req.getHeader("X-Android-Cert")).isEqualTo("FC23C07C")
        val body = json.parseToJsonElement(req.body.readUtf8()).jsonObject
        assertThat(body["input"]!!.jsonPrimitive.content).isEqualTo("dbs creteil")
        assertThat(body["sessionToken"]!!.jsonPrimitive.content).isEqualTo("session-1")
        assertThat(body["languageCode"]!!.jsonPrimitive.content).isEqualTo("fr")
        assertThat(body).containsKey("locationBias")
        assertThat(body).containsKey("origin")
    }

    @Test fun pickedBusinessResolvesToExactPositionWithNameAndAddress() = runTest {
        server.enqueue(MockResponse().setBody(autocomplete))
        server.enqueue(MockResponse().setBody(details))
        val c = client()
        val s = c.autocomplete("dbs creteil", null, "s").first()
        val p = c.details(s, "s")
        assertThat(p.resolved).isTrue()
        assertThat(p.lat).isWithin(1e-6).of(48.7882687)
        assertThat(p.label).isEqualTo("DBS - le drive du Groupe CGR, 3B Av. des Petites Haies, 94000 Créteil")
        assertThat(p.houseNumber).isEqualTo("3B")
        assertThat(p.street).isEqualTo("Avenue des Petites Haies")
        assertThat(p.postcode).isEqualTo("94000")
        assertThat(p.city).isEqualTo("Créteil")
        server.takeRequest()
        val d = server.takeRequest()
        assertThat(d.path).isEqualTo("/v1/places/ChIJdbs?languageCode=fr&regionCode=fr&sessionToken=s")
        // Champs « Essentials » uniquement (tarif le plus bas).
        assertThat(d.getHeader("X-Goog-FieldMask")).isEqualTo("formattedAddress,location,addressComponents,types")
    }

    @Test fun clearMessagesForKeyConfigurationErrors() = runTest {
        server.enqueue(MockResponse().setResponseCode(400).setBody(
            """{"error":{"code":400,"message":"API key not valid. Please pass a valid API key.","status":"INVALID_ARGUMENT","details":[{"reason":"API_KEY_INVALID"}]}}"""))
        val e = runCatching { client().autocomplete("x y z", null, "s") }.exceptionOrNull()
        assertThat(e?.message).contains("Clé Google Places invalide")
        assertThat(GooglePlacesClient.explainError(403, """{"error":{"message":"Requests from this Android client application <empty> are blocked.","status":"PERMISSION_DENIED","details":[{"reason":"API_KEY_ANDROID_APP_BLOCKED"}]}}""", json))
            .contains("empreinte SHA-1")
        assertThat(GooglePlacesClient.explainError(403, """{"error":{"message":"Places API (New) has not been used in project 1 before or it is disabled.","details":[{"reason":"SERVICE_DISABLED"}]}}""", json))
            .contains("Places API (New)")
    }

    @Test fun withoutKeyGooglePlacesIsSkippedInGeocodingChain() = runTest {
        val g = GooglePlacesGeocoder(client(key = null))
        assertThat(g.search("dbs creteil", null, 5)).isEmpty()
        assertThat(server.requestCount).isEqualTo(0)
    }

    @Test fun geocodingChainResolvesBestGoogleSuggestion() = runTest {
        server.enqueue(MockResponse().setBody(autocomplete))
        server.enqueue(MockResponse().setBody(details))
        val r = GooglePlacesGeocoder(client()).search("dbs creteil", null, 5)
        assertThat(r).hasSize(1)
        assertThat(r[0].postcode).isEqualTo("94000")
    }

    @Test fun businessNameMustBeFoundBeforeTownAlone() {
        // Cas réel signalé : « dbs Créteil » renvoyait la commune « Créteil » en tête.
        val town = GeocodeCandidate("Créteil", postcode = "94000", city = "Créteil", lat = 48.79, lng = 2.45, score = 0.85, type = "municipality", provider = "IGN Géoplateforme")
        val street = GeocodeCandidate("Rue Henri 94000 Créteil", street = "Rue Henri", city = "Créteil", lat = 48.78, lng = 2.46, score = 0.36, type = "street", provider = "IGN Géoplateforme")
        val shop = GeocodeCandidate("DBS, 3 B avenue des Petites Haies 94000 Créteil", title = "DBS", city = "Créteil", lat = 48.788, lng = 2.437, score = 0.7, type = "poi", provider = "Google (téléphone)")
        assertThat(GeocodingService.coverage("dbs Créteil", town)).isEqualTo(0.5)
        assertThat(GeocodingService.isSatisfying("dbs Créteil", listOf(town, street))).isFalse()
        assertThat(GeocodingService.merge("dbs Créteil", listOf(town, street, shop)).first()).isEqualTo(shop)
        // Saisie en cours et faute de frappe tolérées.
        assertThat(GeocodingService.coverage("dbs cret", shop)).isEqualTo(1.0)
        assertThat(GeocodingService.coverage("dbs creteill", shop)).isEqualTo(1.0)
    }
}
