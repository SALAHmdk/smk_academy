package com.smktech.livareo.data.files

import com.google.common.truth.Truth.assertThat
import com.smktech.livareo.domain.model.LatLng
import com.smktech.livareo.domain.parsing.AddressExtractor
import com.smktech.livareo.platform.NavigationLauncher
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner

/** Fusion règles + IA pour le scan de feuilles, et itinéraire Google Maps avec circulation. */
@RunWith(RobolectricTestRunner::class)
class AiAddressFinderTest {
    @Test fun freeTextAddressIsSplitIntoFields() {
        val d = AiAddressFinder.draftFrom("12 bis avenue de la République, 94000 Créteil")
        assertThat(d.houseNumber).isEqualTo("12bis")
        assertThat(d.street).isEqualTo("avenue de la République")
        assertThat(d.postcode).isEqualTo("94000")
        assertThat(d.city).isEqualTo("Créteil")
        val d2 = AiAddressFinder.draftFrom("3 B av des Petites Haies 94000 CRETEIL France")
        assertThat(d2.houseNumber).isEqualTo("3B")
        assertThat(d2.city).isEqualTo("CRETEIL")
    }

    @Test fun aiAddsOnlyAddressesTheRulesMissed() {
        // Feuille libre : une adresse bien structurée (lue par règles) et une sur une seule ligne avec un nom.
        val sheet = """
            Tournée du lundi
            Dupont
            8 rue Victor Hugo
            94000 Créteil
            Mme Martin 27 rue de Valenton 94000 Créteil tel 06 12 34 56 78
        """.trimIndent()
        val rules = AddressExtractor.extract(sheet)
        val ai = listOf("8 rue Victor Hugo 94000 Créteil", "27 rue de Valenton 94000 Créteil")
        val merged = AiAddressFinder.merge(rules, ai)
        val queries = merged.map { it.draft.addressQuery.lowercase() }
        assertThat(queries.count { it.contains("victor hugo") }).isEqualTo(1)
        assertThat(queries.any { it.contains("valenton") }).isTrue()
        val fromAi = merged.filter { it.draft.uncertainties.any { u -> u.contains("IA") } }
        assertThat(fromAi.all { !it.isSender }).isTrue()
    }

    @Test fun trafficRouteOpensGoogleMapsWithWaypoints() {
        val pts = (1..12).map { LatLng(48.7 + it / 100.0, 2.4) to "arrêt $it" }
        val url = NavigationLauncher.routeUrl(pts)!!
        assertThat(url).startsWith("https://www.google.com/maps/dir/?api=1&travelmode=driving&destination=")
        // 9 étapes + destination au maximum (limite Google Maps).
        assertThat(url.substringAfter("waypoints=").split("%7C")).hasSize(9)
        assertThat(url).contains("destination=48.8%2C2.4")
        assertThat(NavigationLauncher.routeUrl(emptyList())).isNull()
        // Arrêt sans position : l'adresse texte est utilisée.
        assertThat(NavigationLauncher.routeUrl(listOf(null to "3 B av des Petites Haies Créteil"))).contains("destination=3%20B%20av")
    }
}
