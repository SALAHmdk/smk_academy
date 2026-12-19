package com.smktech.livareo.data.remote

import com.google.common.truth.Truth.assertThat
import com.smktech.livareo.domain.model.GeocodeQuality
import com.smktech.livareo.domain.model.LatLng
import com.smktech.livareo.domain.model.OptimizationMode
import com.smktech.livareo.domain.optimization.OptProblem
import com.smktech.livareo.domain.optimization.OptStop
import com.smktech.livareo.domain.optimization.TravelMatrix
import com.smktech.livareo.domain.optimization.UnassignedReason
import kotlinx.serialization.json.Json
import kotlinx.serialization.json.int
import kotlinx.serialization.json.jsonArray
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.jsonPrimitive
import okhttp3.OkHttpClient
import org.junit.Test

class GeocodingParsingTest {
    private val json = Json { ignoreUnknownKeys = true }

    // Réponse au format Géoplateforme IGN (GeoJSON), valeurs fictives.
    private val ign = """
        {"type":"FeatureCollection","features":[
          {"type":"Feature","geometry":{"type":"Point","coordinates":[2.4411,48.8611]},
           "properties":{"label":"25 Rue de la République 93100 Montreuil","score":0.94,"housenumber":"25","street":"Rue de la République","postcode":"93100","city":"Montreuil","type":"housenumber"}},
          {"type":"Feature","geometry":{"type":"Point","coordinates":[2.4400,48.8600]},
           "properties":{"label":"Rue de la République 93100 Montreuil","score":0.71,"name":"Rue de la République","postcode":"93100","city":"Montreuil","type":"street"}}
        ]}
    """.trimIndent()

    @Test fun parsesIgnFeatures() {
        val c = IgnGeocoder.parseFeatures(ign, "IGN", json)
        assertThat(c).hasSize(2)
        assertThat(c[0].lat).isWithin(1e-6).of(48.8611)
        assertThat(c[0].lng).isWithin(1e-6).of(2.4411)
        assertThat(c[0].houseNumber).isEqualTo("25")
        assertThat(c[1].street).isEqualTo("Rue de la République")
    }

    @Test fun confidentOnlyWhenNumberMatches() {
        val c = IgnGeocoder.parseFeatures(ign, "IGN", json)
        val ok = GeocodingService.evaluate("25 rue de la République Montreuil", c)
        assertThat(ok.quality).isEqualTo(GeocodeQuality.VALIDATED)
        val wrongNumber = GeocodingService.evaluate("27 rue de la République Montreuil", c)
        assertThat(wrongNumber.confident).isNull()
        assertThat(wrongNumber.numberVerified).isFalse()
        assertThat(wrongNumber.message).contains("27")
    }

    @Test fun ambiguousIsNeverAutoCorrected() {
        val two = listOf(
            GeocodeCandidate("1 Rue Victor Hugo 92100 Boulogne", "1", "Rue Victor Hugo", "92100", "Boulogne", 48.8, 2.2, 0.90, "housenumber", "IGN"),
            GeocodeCandidate("1 Rue Victor Hugo 93100 Montreuil", "1", "Rue Victor Hugo", "93100", "Montreuil", 48.86, 2.44, 0.89, "housenumber", "IGN"),
        )
        val v = GeocodingService.evaluate("1 rue Victor Hugo", two)
        assertThat(v.ambiguous).isTrue()
        assertThat(v.confident).isNull()
        assertThat(v.quality).isEqualTo(GeocodeQuality.APPROXIMATE)
    }

    @Test fun emptyIsFailed() {
        assertThat(GeocodingService.evaluate("zzz", emptyList()).quality).isEqualTo(GeocodeQuality.FAILED)
    }
}

class PolylineTest {
    @Test fun decodesGoogleReferencePolyline() {
        val pts = Polyline.decode("_p~iF~ps|U_ulLnnqC_mqNvxq`@", precision = 5)
        assertThat(pts).hasSize(3)
        assertThat(pts[0].lat).isWithin(1e-5).of(38.5); assertThat(pts[0].lng).isWithin(1e-5).of(-120.2)
        assertThat(pts[2].lat).isWithin(1e-5).of(43.252); assertThat(pts[2].lng).isWithin(1e-5).of(-126.453)
    }
}

class VroomTest {
    private val json = Json { ignoreUnknownKeys = true }
    private val pts = listOf(LatLng(48.85, 2.35), LatLng(48.86, 2.36), LatLng(48.87, 2.33), LatLng(48.85, 2.35))
    private val problem = OptProblem(
        TravelMatrix.haversine(pts), 0, 3,
        listOf(OptStop("a", 1, 120, windowEnd = 3600), OptStop("b", 2, 60)), OptimizationMode.FASTEST, capacity = 10,
    )
    private val vroom = VroomOptimizer(OkHttpClient(), "http://localhost", json)

    @Test fun buildsMatrixRequest() {
        val req = json.parseToJsonElement(vroom.buildRequest(problem)).jsonObject
        val v = req["vehicles"]!!.jsonArray[0].jsonObject
        assertThat(v["start_index"]!!.jsonPrimitive.int).isEqualTo(0)
        assertThat(v["end_index"]!!.jsonPrimitive.int).isEqualTo(3)
        val jobs = req["jobs"]!!.jsonArray
        assertThat(jobs).hasSize(2)
        assertThat(jobs[0].jsonObject["location_index"]!!.jsonPrimitive.int).isEqualTo(1)
        assertThat(jobs[0].jsonObject["time_windows"]).isNotNull()
        assertThat(req["matrices"]!!.jsonObject["car"]!!.jsonObject["durations"]!!.jsonArray).hasSize(4)
    }

    @Test fun parsesSolutionAndUnassigned() {
        val body = """{"code":0,"routes":[{"steps":[{"type":"start"},{"type":"job","id":2},{"type":"end"}]}],"unassigned":[{"id":1}]}"""
        val r = vroom.parseResponse(problem, body, 12)
        assertThat(r.orderedIds).containsExactly("b")
        assertThat(r.unassigned.single().stopId).isEqualTo("a")
        assertThat(r.unassigned.single().reason).isEqualTo(UnassignedReason.WINDOW_CONFLICT)
    }

    @Test fun refusesAdvancedConstraints() {
        assertThat(vroom.supports(problem)).isTrue()
        assertThat(vroom.supports(problem.copy(stops = problem.stops.map { it.copy(locked = true) }))).isFalse()
        assertThat(vroom.supports(problem.copy(mode = OptimizationMode.MANUAL))).isFalse()
    }
}
