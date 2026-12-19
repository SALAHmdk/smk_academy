package com.smktech.livareo.ui

import android.app.Application
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Inbox
import androidx.compose.ui.test.assertIsDisplayed
import androidx.compose.ui.test.junit4.createComposeRule
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.test.performClick
import com.google.common.truth.Truth.assertThat
import com.smktech.livareo.data.repo.ThemeMode
import com.smktech.livareo.domain.model.DeadlineRisk
import com.smktech.livareo.domain.model.StopStatus
import com.smktech.livareo.ui.components.EmptyState
import com.smktech.livareo.ui.components.Lang
import com.smktech.livareo.ui.components.ProvideLang
import com.smktech.livareo.ui.components.RiskBadge
import com.smktech.livareo.ui.components.StatusChip
import com.smktech.livareo.ui.screens.BarChart
import com.smktech.livareo.ui.screens.ProblemDialog
import com.smktech.livareo.ui.theme.LivareoTheme
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode

@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@Config(sdk = [35], application = Application::class)
class ComponentsUiTest {
    @get:Rule val compose = createComposeRule()

    @Test fun statusAndRiskAreLabelledNotColourOnly() {
        compose.setContent {
            LivareoTheme(ThemeMode.LIGHT) {
                StatusChip(StopStatus.ABSENT)
                RiskBadge(DeadlineRisk.LATE, -12)
            }
        }
        compose.onNodeWithText("Client absent").assertIsDisplayed()
        compose.onNodeWithText("En retard", substring = true).assertIsDisplayed()
    }

    @Test fun problemDialogReturnsChosenReason() {
        var result: StopStatus? = null
        compose.setContent { LivareoTheme(ThemeMode.LIGHT) { ProblemDialog(onDismiss = {}) { s, _ -> result = s } } }
        compose.onNodeWithText("Accès impossible").performClick()
        compose.onNodeWithText("Enregistrer").performClick()
        assertThat(result).isEqualTo(StopStatus.NO_ACCESS)
    }

    @Test fun englishTranslation() {
        compose.setContent {
            ProvideLang(Lang.EN) { LivareoTheme(ThemeMode.DARK) { EmptyState(Icons.Filled.Inbox, "Titre", "Message") ; BarChart(listOf("L", "M"), listOf(3.0, 5.0), "", false) } }
        }
        compose.onNodeWithText("Tap a bar to see its value").assertIsDisplayed()
    }
}
