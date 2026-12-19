package com.smktech.livareo.ui.theme

import androidx.compose.foundation.IndicationNodeFactory
import androidx.compose.foundation.LocalIndication
import androidx.compose.foundation.interaction.InteractionSource
import androidx.compose.foundation.interaction.PressInteraction
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.material.ripple.RippleAlpha
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.LocalRippleConfiguration
import androidx.compose.material3.RippleConfiguration
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.drawscope.ContentDrawScope
import androidx.compose.ui.node.DelegatableNode
import androidx.compose.ui.node.DrawModifierNode
import androidx.compose.ui.node.invalidateDraw
import kotlinx.coroutines.launch
import androidx.compose.material3.ColorScheme
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Shapes
import androidx.compose.material3.Typography
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.Immutable
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.Font
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.foundation.shape.RoundedCornerShape
import com.smktech.livareo.R
import com.smktech.livareo.data.repo.ThemeMode

/**
 * Charte Livaréo, déclinée dans le langage visuel Apple (HIG) : fonds groupés gris clair / noir,
 * cellules blanches / gris anthracite, texte quasi noir, une seule teinte interactive (le bleu Livaréo),
 * couleurs d'état réservées à l'état.
 */
object Brand {
    val Navy = Color(0xFF081E33)
    /** Bleu officiel du logo. */
    val Blue = Color(0xFF087EBE)
    /** Teinte interactive en mode clair : bleu Livaréo légèrement approfondi (contraste ≥ 4,5:1 sur fond gris). */
    val Tint = Color(0xFF0874B0)
    val TintDark = Color(0xFF3FA9F5)
    val Turquoise = Color(0xFF3DE8BA)
    val BackgroundLight = Color(0xFFF2F2F7)
    val TextDark = Color(0xFF000000)
    // États : vert = terminé, orange = à risque, rouge = erreur / retard (variantes « accessibles » Apple, AA sur blanc).
    val Success = Color(0xFF1F7A35)
    val Warning = Color(0xFFC93400)
    val Danger = Color(0xFFD70015)
    val SuccessDark = Color(0xFF30D158)
    val WarningDark = Color(0xFFFF9F0A)
    val DangerDark = Color(0xFFFF453A)
}

/** Couleurs « système » façon iOS, accessibles hors du schéma Material. */
@Immutable
data class AppleColors(
    val groupedBackground: Color,
    val cell: Color,
    val cellPressed: Color,
    val separator: Color,
    val secondaryLabel: Color,
    val tertiaryLabel: Color,
    val fill: Color,
    val glass: Color,
    val glassBorder: Color,
    /** Segment sélectionné d'un contrôle segmenté. */
    val segment: Color = Color.White,
)

val LocalAppleColors = staticCompositionLocalOf {
    AppleColors(Color(0xFFF2F2F7), Color.White, Color(0xFFE5E5EA), Color(0x4A3C3C43), Color(0xFF6E6E73), Color(0x4D3C3C43), Color(0xFFE9E9EE), Color(0xD9FFFFFF), Color(0x1F000000))
}

private val LightApple = AppleColors(
    groupedBackground = Color(0xFFF2F2F7), cell = Color.White, cellPressed = Color(0xFFE5E5EA),
    separator = Color(0x4A3C3C43), secondaryLabel = Color(0xFF6E6E73), tertiaryLabel = Color(0x4D3C3C43),
    fill = Color(0xFFE9E9EE), glass = Color(0xE6F9F9FB), glassBorder = Color(0x1F000000),
)
private val DarkApple = AppleColors(
    groupedBackground = Color(0xFF000000), cell = Color(0xFF1C1C1E), cellPressed = Color(0xFF2C2C2E),
    separator = Color(0x99545458), secondaryLabel = Color(0xFF98989D), tertiaryLabel = Color(0x4DEBEBF5),
    fill = Color(0xFF2C2C2E), glass = Color(0xE01C1C1E), glassBorder = Color(0x26FFFFFF), segment = Color(0xFF636366),
)

@Immutable
data class StatusColors(val success: Color, val warning: Color, val danger: Color, val onStatus: Color)

val LocalStatusColors = staticCompositionLocalOf { StatusColors(Brand.Success, Brand.Warning, Brand.Danger, Color.White) }

private val Light: ColorScheme = lightColorScheme(
    primary = Brand.Tint, onPrimary = Color.White,
    primaryContainer = Color(0xFFE1EFF8), onPrimaryContainer = Brand.Navy,
    secondary = Brand.Tint, onSecondary = Color.White,
    secondaryContainer = Color(0xFFE1EFF8), onSecondaryContainer = Brand.Navy,
    tertiary = Brand.Navy, onTertiary = Color.White,
    background = Brand.BackgroundLight, onBackground = Brand.TextDark,
    surface = Color.White, onSurface = Brand.TextDark,
    surfaceVariant = Color(0xFFE9E9EE), onSurfaceVariant = Color(0xFF6E6E73),
    surfaceContainerLowest = Color.White, surfaceContainerLow = Color.White, surfaceContainer = Color.White,
    surfaceContainerHigh = Color(0xFFF2F2F7), surfaceContainerHighest = Color(0xFFE9E9EE),
    surfaceBright = Color.White, surfaceDim = Color(0xFFE5E5EA), surfaceTint = Color.Transparent,
    inverseSurface = Color(0xFF1C1C1E), inverseOnSurface = Color(0xFFF5F5F7), inversePrimary = Brand.TintDark,
    outline = Color(0xFFC6C6C8), outlineVariant = Color(0xFFE5E5EA),
    error = Brand.Danger, onError = Color.White, errorContainer = Color(0xFFFFE5E7), onErrorContainer = Color(0xFF5C0009),
    scrim = Color(0x66000000),
)

private val Dark: ColorScheme = darkColorScheme(
    primary = Brand.TintDark, onPrimary = Brand.Navy,
    primaryContainer = Color(0xFF0B3A5C), onPrimaryContainer = Color(0xFFD6ECF8),
    secondary = Brand.TintDark, onSecondary = Brand.Navy,
    secondaryContainer = Color(0xFF0B3A5C), onSecondaryContainer = Color(0xFFD6ECF8),
    tertiary = Brand.Turquoise, onTertiary = Brand.Navy,
    background = Color(0xFF000000), onBackground = Color(0xFFF5F5F7),
    surface = Color(0xFF1C1C1E), onSurface = Color(0xFFF5F5F7),
    surfaceVariant = Color(0xFF2C2C2E), onSurfaceVariant = Color(0xFF98989D),
    surfaceContainerLowest = Color(0xFF000000), surfaceContainerLow = Color(0xFF1C1C1E), surfaceContainer = Color(0xFF1C1C1E),
    surfaceContainerHigh = Color(0xFF2C2C2E), surfaceContainerHighest = Color(0xFF3A3A3C),
    surfaceBright = Color(0xFF2C2C2E), surfaceDim = Color(0xFF000000), surfaceTint = Color.Transparent,
    inverseSurface = Color(0xFFF5F5F7), inverseOnSurface = Color(0xFF1C1C1E), inversePrimary = Brand.Tint,
    outline = Color(0xFF545458), outlineVariant = Color(0xFF38383A),
    error = Brand.DangerDark, onError = Color.Black, errorContainer = Color(0xFF4A0E0B), onErrorContainer = Color(0xFFFFDAD6),
    scrim = Color(0x99000000),
)

/** Inter (SIL Open Font License 1.1) : alternative libre la plus proche de la police système d'Apple. */
val Inter = FontFamily(
    Font(R.font.inter_regular, FontWeight.Normal),
    Font(R.font.inter_medium, FontWeight.Medium),
    Font(R.font.inter_semibold, FontWeight.SemiBold),
    Font(R.font.inter_bold, FontWeight.Bold),
)

/** Échelle typographique iOS (Large Title 34, Title 1 28, Title 2 22, Title 3 20, Headline/Body 17, Subheadline 15, Footnote 13, Caption 12/11). */
private fun style(size: Int, line: Int, weight: FontWeight, tracking: Double) =
    TextStyle(fontFamily = Inter, fontWeight = weight, fontSize = size.sp, lineHeight = line.sp, letterSpacing = tracking.sp)

val LivareoTypography = Typography(
    displayLarge = style(48, 54, FontWeight.Bold, -1.0),
    displayMedium = style(40, 46, FontWeight.Bold, -0.8),
    displaySmall = style(34, 41, FontWeight.Bold, -0.6),
    headlineLarge = style(34, 41, FontWeight.Bold, -0.6),
    headlineMedium = style(28, 34, FontWeight.Bold, -0.5),
    headlineSmall = style(22, 28, FontWeight.Bold, -0.35),
    titleLarge = style(20, 25, FontWeight.SemiBold, -0.3),
    titleMedium = style(17, 22, FontWeight.SemiBold, -0.2),
    titleSmall = style(15, 20, FontWeight.SemiBold, -0.1),
    bodyLarge = style(17, 22, FontWeight.Normal, -0.2),
    bodyMedium = style(15, 20, FontWeight.Normal, -0.1),
    bodySmall = style(13, 18, FontWeight.Normal, 0.0),
    labelLarge = style(17, 22, FontWeight.SemiBold, -0.2),
    labelMedium = style(13, 18, FontWeight.Medium, 0.0),
    labelSmall = style(11, 13, FontWeight.Medium, 0.05),
)

val LivareoShapes = Shapes(
    extraSmall = RoundedCornerShape(8.dp), small = RoundedCornerShape(10.dp), medium = RoundedCornerShape(12.dp),
    large = RoundedCornerShape(16.dp), extraLarge = RoundedCornerShape(26.dp),
)

val BigNumber = TextStyle(fontFamily = Inter, fontWeight = FontWeight.Bold, fontSize = 34.sp, lineHeight = 41.sp, letterSpacing = (-0.6).sp)

/**
 * Retour visuel au toucher façon iOS : la zone s'assombrit légèrement (pas d'onde Material).
 */
private object DimIndication : IndicationNodeFactory {
    override fun create(interactionSource: InteractionSource): DelegatableNode = DimNode(interactionSource)
    override fun equals(other: Any?) = other === this
    override fun hashCode() = 7

    private class DimNode(private val source: InteractionSource) : Modifier.Node(), DrawModifierNode {
        private var pressed = false
        override fun onAttach() {
            coroutineScope.launch {
                val presses = mutableListOf<PressInteraction.Press>()
                source.interactions.collect { i ->
                    when (i) {
                        is PressInteraction.Press -> presses += i
                        is PressInteraction.Release -> presses -= i.press
                        is PressInteraction.Cancel -> presses -= i.press
                    }
                    val now = presses.isNotEmpty()
                    if (now != pressed) { pressed = now; invalidateDraw() }
                }
            }
        }
        override fun ContentDrawScope.draw() {
            drawContent()
            if (pressed) drawRect(Color.Gray.copy(alpha = 0.18f))
        }
    }
}

/** Ondes Material réduites au minimum là où un composant Material les impose (cartes, puces). */
@OptIn(ExperimentalMaterial3Api::class)
private val SubtleRipple = RippleConfiguration(
    color = Color.Gray,
    rippleAlpha = RippleAlpha(draggedAlpha = 0.06f, focusedAlpha = 0.06f, hoveredAlpha = 0.04f, pressedAlpha = 0.10f),
)

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun LivareoTheme(mode: ThemeMode = ThemeMode.SYSTEM, content: @Composable () -> Unit) {
    val dark = when (mode) { ThemeMode.SYSTEM -> isSystemInDarkTheme(); ThemeMode.LIGHT -> false; ThemeMode.DARK -> true }
    val status = if (dark) StatusColors(Brand.SuccessDark, Brand.WarningDark, Brand.DangerDark, Color.Black)
    else StatusColors(Brand.Success, Brand.Warning, Brand.Danger, Color.White)
    MaterialTheme(colorScheme = if (dark) Dark else Light, typography = LivareoTypography, shapes = LivareoShapes) {
        CompositionLocalProvider(
            LocalStatusColors provides status,
            LocalAppleColors provides if (dark) DarkApple else LightApple,
            LocalIndication provides DimIndication,
            LocalRippleConfiguration provides SubtleRipple,
            content = content,
        )
    }
}
