package com.smktech.livareo.ui

import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.onAllNodesWithText
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.test.assertIsDisplayed
import androidx.compose.ui.test.hasSetTextAction
import androidx.compose.ui.test.hasText
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.onRoot
import androidx.compose.ui.test.printToString
import androidx.compose.ui.test.performScrollTo
import androidx.compose.ui.test.performTextInput
import androidx.compose.ui.test.performTextClearance
import com.smktech.livareo.MainActivity
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode

/**
 * Démarrage réel de l'application (Application Hilt, base Room, DataStore, navigation) :
 * vérifie qu'aucun plantage ne survient et que l'accueil de première utilisation s'affiche.
 */
@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@Config(sdk = [35], qualifiers = "w393dp-h852dp-xhdpi") // taille d'un téléphone courant (6,1")
class AppStartupTest {
    @get:Rule val compose = createAndroidComposeRule<MainActivity>()

    @Test fun launchesToOnboarding() {
        // L'écran de marque s'affiche puis laisse place à la présentation (première utilisation).
        compose.mainClock.advanceTimeBy(5_000)
        // Langue du système de test : anglais par défaut sous Robolectric (« Skip »), français sur un appareil français (« Passer »).
        fun found(t: String) = compose.onAllNodesWithText(t).fetchSemanticsNodes().isNotEmpty()
        compose.waitUntil(15_000) { found("Passer") || found("Skip") }
        compose.onNodeWithText(if (found("Passer")) "Passer" else "Skip").assertIsDisplayed()
    }

    private fun waitText(t: String) = try {
        compose.waitUntil(15_000) { compose.onAllNodesWithText(t, substring = true, useUnmergedTree = true).fetchSemanticsNodes().isNotEmpty() }
    } catch (e: Throwable) {
        println(compose.onRoot(useUnmergedTree = true).printToString(maxDepth = 30)); throw e
    }
    private fun click(t: String) {
        try {
            compose.waitUntil(15_000) { compose.onAllNodesWithText(t, useUnmergedTree = true).fetchSemanticsNodes().isNotEmpty() }
        } catch (e: Throwable) {
            println(compose.onRoot(useUnmergedTree = true).printToString(maxDepth = 30)); throw e
        }
        compose.onAllNodesWithText(t, useUnmergedTree = true)[0].performClick()
    }

    /** Parcours : présentation → création d'une tournée → détail → onglets → réglages, à propos, confidentialité. */
    @Test fun mainNavigationFlow() {
        compose.mainClock.advanceTimeBy(5_000)
        click("Skip")
        waitText("No route today")
        click("Routes")
        click("New route")
        waitText("Route name")
        compose.onNode(hasSetTextAction() and hasText("Route name")).performTextClearance()
        compose.onNode(hasSetTextAction() and hasText("Route name")).performTextInput("Tournée de test fictive")
        compose.onNode(hasText("Save") and !hasSetTextAction()).performScrollTo().performClick()
        // Écran de détail de la tournée créée (actions propres à cet écran).
        waitText("No stops")
        click("Loading")
        waitText("Nothing to load")
        compose.activity.onBackPressedDispatcher.onBackPressed()
        waitText("No stops")
        compose.activity.onBackPressedDispatcher.onBackPressed()
        waitText("Tournée de test fictive")
        click("Scan")
        click("Stats")
        waitText("Success rate")
        click("Profile")
        waitText("Vehicle")
        compose.onNodeWithText("About SMKTECH").performScrollTo().performClick()
        waitText("© SMKTECH")
        compose.activity.onBackPressedDispatcher.onBackPressed()
        compose.onNodeWithText("Privacy & data").performScrollTo().performClick()
        waitText("Export all my data")
    }
}
