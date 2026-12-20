package com.smktech.livareo.ui

import android.graphics.Bitmap
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.onAllNodesWithText
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.performScrollTo
import com.smktech.livareo.MainActivity
import com.smktech.livareo.data.db.StopEntity
import com.smktech.livareo.data.db.TourEntity
import com.smktech.livareo.di.RepositoryEntryPoint
import com.smktech.livareo.domain.model.GeocodeQuality
import com.smktech.livareo.domain.model.Priority
import com.smktech.livareo.domain.model.StopStatus
import com.smktech.livareo.domain.model.TimeWindowKind
import dagger.hilt.android.EntryPointAccessors
import kotlinx.coroutines.runBlocking
import androidx.compose.ui.test.onNodeWithContentDescription
import org.junit.Assume.assumeTrue
import org.junit.Before
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode
import java.io.File

/**
 * Captures d'écran de contrôle du design, avec une tournée FICTIVE (noms et adresses inventés).
 * Désactivé par défaut ; lancer avec -Pscreenshots=true. Images dans app/build/screenshots/.
 */
abstract class ScreenshotBase {
    @get:Rule val compose = createAndroidComposeRule<MainActivity>()
    abstract val suffix: String

    @Before fun enabled() = assumeTrue(System.getProperty("livareo.screenshots") == "true")

    private fun has(t: String) = compose.onAllNodesWithText(t, substring = true, useUnmergedTree = true).fetchSemanticsNodes().isNotEmpty()
    private fun waitText(t: String) = compose.waitUntil(15_000) { has(t) }
    private fun click(t: String) {
        waitText(t)
        val n = compose.onAllNodesWithText(t, useUnmergedTree = true)
        runCatching { n[0].performScrollTo() }
        n[0].performClick()
    }
    private fun back() = compose.activity.onBackPressedDispatcher.onBackPressed()

    private fun shot(name: String) {
        compose.waitForIdle()
        compose.mainClock.advanceTimeBy(800)
        val view = compose.activity.window.decorView
        val bmp = Bitmap.createBitmap(view.width, view.height, Bitmap.Config.ARGB_8888)
        compose.runOnUiThread { view.draw(android.graphics.Canvas(bmp)) }
        val dir = File(System.getProperty("user.dir"), "build/screenshots").apply { mkdirs() }
        File(dir, "$name$suffix.png").outputStream().use { bmp.compress(Bitmap.CompressFormat.PNG, 100, it) }
    }

    private fun seed() = runBlocking {
        val repo = EntryPointAccessors.fromApplication(compose.activity.applicationContext, RepositoryEntryPoint::class.java).tourRepository()
        val tourId = repo.saveTour(TourEntity(name = "Tournée Lyon 7e (fictive)", startLabel = "Dépôt fictif"))
        val stops = listOf(
            Triple("Mme Exemple", "12 avenue Jean Jaurès", 45.7483 to 4.8432),
            Triple("Boulangerie Démo", "3 rue de Marseille", 45.7525 to 4.8410),
            Triple("M. Test", "48 rue Garibaldi", 45.7490 to 4.8520),
            Triple("Société Fictive", "7 place Jean Macé", 45.7457 to 4.8420),
            Triple("Client Démo", "21 rue de Gerland", 45.7350 to 4.8360),
        )
        val ids = stops.mapIndexed { i, (name, addr, ll) ->
            repo.saveStop(StopEntity(
                tourId = tourId, sequence = i, entryIndex = i, customerName = name, addressLine = addr,
                postcode = "69007", city = "Lyon", lat = ll.first, lng = ll.second, geocodeQuality = GeocodeQuality.VALIDATED,
                priority = if (i == 1) Priority.URGENT else Priority.NORMAL,
                windowKind = if (i == 2) TimeWindowKind.BEFORE else TimeWindowKind.NONE, windowEndMin = if (i == 2) 11 * 60 else null,
                parcelCount = i % 3 + 1,
            ))
        }
        repo.updateStopStatus(ids[3], StopStatus.DELIVERED)
    }

    @Test fun captureMainScreens() {
        compose.mainClock.advanceTimeBy(5_000)
        // La présentation n'apparaît qu'au premier lancement du processus de test.
        runCatching { compose.waitUntil(6_000) { has("Passer") } }
        if (has("Passer")) click("Passer")
        waitText("Aucune tournée")
        shot("01_accueil_vide")
        seed()
        click("Tournées")
        waitText("Tournée Lyon 7e")
        shot("03_tournees")
        click("Accueil")
        waitText("Tournée Lyon 7e")
        shot("02_accueil")
        click("Tournées")
        click("Tournée Lyon 7e (fictive)")
        waitText("Mme Exemple")
        shot("04_detail_tournee")
        click("Mme Exemple")
        waitText("12 avenue Jean Jaurès")
        shot("05_arret")
        back()
        compose.onNodeWithContentDescription("Plus").performClick(); click("Autres modes d'ajout…"); waitText("Saisie détaillée"); shot("10_ajouter")
        click("Saisie détaillée (créneau, code, instructions…)"); waitText("Adresse"); shot("11_formulaire_arret")
        back()
        runCatching { click(if (has("Continuer")) "Continuer" else "Démarrer"); waitText("Livré"); shot("12_mode_livreur"); back() }
        back()
        click("Scanner"); shot("06_scanner")
        click("Statistiques"); shot("07_statistiques")
        click("Profil"); waitText("Véhicule"); shot("08_profil")
        click("Réglages"); shot("09_reglages")
    }
}

@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@Config(sdk = [35], qualifiers = "fr-rFR-w393dp-h852dp-xhdpi")
class ScreenshotLightTest : ScreenshotBase() { override val suffix = "" }

@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@Config(sdk = [35], qualifiers = "fr-rFR-w393dp-h852dp-night-xhdpi")
class ScreenshotDarkTest : ScreenshotBase() { override val suffix = "_sombre" }
