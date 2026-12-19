package com.smktech.livareo.data.remote

import com.google.common.truth.Truth.assertThat
import com.smktech.livareo.BuildConfig
import com.smktech.livareo.data.repo.AppSettings
import com.smktech.livareo.data.repo.MapType
import org.junit.Test

/** Fond satellite : source IGN gratuite, chiffrée, au format de tuiles attendu par MapLibre. */
class SatelliteSourceTest {
    private val url = BuildConfig.DEFAULT_SATELLITE_TILES

    @Test fun defaultSourceIsIgnOrthophotoOverHttps() {
        assertThat(url).startsWith("https://data.geopf.fr/")
        assertThat(url).contains("LAYER=ORTHOIMAGERY.ORTHOPHOTOS")
        assertThat(url).contains("TILEMATRIXSET=PM")
        listOf("{z}", "{x}", "{y}").forEach { assertThat(url).contains(it) }
        assertThat(url.lowercase()).doesNotContain("apikey")
    }

    @Test fun planIsDefaultSoExistingUsersSeeNoChange() {
        assertThat(AppSettings().mapType).isEqualTo(MapType.PLAN)
        assertThat(MapType.entries.map { it.name }).containsExactly("PLAN", "SATELLITE", "HYBRID").inOrder()
    }
}
