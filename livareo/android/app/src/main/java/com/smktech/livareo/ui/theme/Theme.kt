package com.smktech.livareo.ui.theme

import androidx.compose.foundation.isSystemInDarkTheme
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
import androidx.compose.ui.text.ExperimentalTextApi
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.Font
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontVariation
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.foundation.shape.RoundedCornerShape
import com.smktech.livareo.R
import com.smktech.livareo.data.repo.ThemeMode

/** Charte Livaréo. */
object Brand {
    val Navy = Color(0xFF081E33)
    val Blue = Color(0xFF087EBE)
    val Turquoise = Color(0xFF3DE8BA)
    val BackgroundLight = Color(0xFFF5F7FA)
    val TextDark = Color(0xFF111827)
    // États : vert = terminé, orange = à risque, rouge = erreur / retard (contrastes AA vérifiés sur blanc).
    val Success = Color(0xFF15803D)
    val Warning = Color(0xFFB45309)
    val Danger = Color(0xFFB91C1C)
    val SuccessDark = Color(0xFF4ADE80)
    val WarningDark = Color(0xFFFBBF24)
    val DangerDark = Color(0xFFF87171)
}

@Immutable
data class StatusColors(val success: Color, val warning: Color, val danger: Color, val onStatus: Color)

val LocalStatusColors = staticCompositionLocalOf { StatusColors(Brand.Success, Brand.Warning, Brand.Danger, Color.White) }

private val Light: ColorScheme = lightColorScheme(
    primary = Brand.Blue, onPrimary = Color.White,
    primaryContainer = Color(0xFFD6ECF8), onPrimaryContainer = Brand.Navy,
    secondary = Color(0xFF0E7C66), onSecondary = Color.White,
    secondaryContainer = Color(0xFFCDF7EB), onSecondaryContainer = Color(0xFF00382C),
    tertiary = Brand.Navy, onTertiary = Color.White,
    background = Brand.BackgroundLight, onBackground = Brand.TextDark,
    surface = Color.White, onSurface = Brand.TextDark,
    surfaceVariant = Color(0xFFE7ECF2), onSurfaceVariant = Color(0xFF4B5563),
    surfaceContainer = Color.White, surfaceContainerHigh = Color(0xFFF0F3F7), surfaceContainerLow = Color(0xFFFAFBFC),
    outline = Color(0xFFCBD5E1), outlineVariant = Color(0xFFE2E8F0),
    error = Brand.Danger, onError = Color.White,
)

private val Dark: ColorScheme = darkColorScheme(
    primary = Color(0xFF5CB8EA), onPrimary = Color(0xFF00243A),
    primaryContainer = Color(0xFF0B4C72), onPrimaryContainer = Color(0xFFD6ECF8),
    secondary = Brand.Turquoise, onSecondary = Color(0xFF00382C),
    secondaryContainer = Color(0xFF0D4F42), onSecondaryContainer = Color(0xFFCDF7EB),
    tertiary = Brand.Turquoise, onTertiary = Brand.Navy,
    background = Color(0xFF06131F), onBackground = Color(0xFFE5E7EB),
    surface = Color(0xFF0C1E2E), onSurface = Color(0xFFE5E7EB),
    surfaceVariant = Color(0xFF16304A), onSurfaceVariant = Color(0xFFB6C2CF),
    surfaceContainer = Color(0xFF0F2436), surfaceContainerHigh = Color(0xFF14304A), surfaceContainerLow = Color(0xFF0A1A28),
    outline = Color(0xFF3A5269), outlineVariant = Color(0xFF223A50),
    error = Brand.DangerDark, onError = Color(0xFF450A0A),
)

@OptIn(ExperimentalTextApi::class)
private fun manrope(weight: Int) = Font(
    R.font.manrope_variable, FontWeight(weight),
    variationSettings = FontVariation.Settings(FontVariation.weight(weight)),
)

/** Manrope (SIL Open Font License 1.1). */
val Manrope = FontFamily(manrope(400), manrope(500), manrope(600), manrope(700), manrope(800))

private val base = Typography()
val LivareoTypography = Typography(
    displaySmall = base.displaySmall.copy(fontFamily = Manrope, fontWeight = FontWeight.ExtraBold),
    headlineLarge = base.headlineLarge.copy(fontFamily = Manrope, fontWeight = FontWeight.ExtraBold),
    headlineMedium = base.headlineMedium.copy(fontFamily = Manrope, fontWeight = FontWeight.Bold),
    headlineSmall = base.headlineSmall.copy(fontFamily = Manrope, fontWeight = FontWeight.Bold),
    titleLarge = base.titleLarge.copy(fontFamily = Manrope, fontWeight = FontWeight.Bold),
    titleMedium = base.titleMedium.copy(fontFamily = Manrope, fontWeight = FontWeight.SemiBold),
    titleSmall = base.titleSmall.copy(fontFamily = Manrope, fontWeight = FontWeight.SemiBold),
    bodyLarge = base.bodyLarge.copy(fontFamily = Manrope),
    bodyMedium = base.bodyMedium.copy(fontFamily = Manrope),
    bodySmall = base.bodySmall.copy(fontFamily = Manrope),
    labelLarge = base.labelLarge.copy(fontFamily = Manrope, fontWeight = FontWeight.SemiBold),
    labelMedium = base.labelMedium.copy(fontFamily = Manrope, fontWeight = FontWeight.SemiBold),
    labelSmall = base.labelSmall.copy(fontFamily = Manrope, fontWeight = FontWeight.Medium),
)

val LivareoShapes = Shapes(
    extraSmall = RoundedCornerShape(8.dp), small = RoundedCornerShape(12.dp), medium = RoundedCornerShape(16.dp),
    large = RoundedCornerShape(22.dp), extraLarge = RoundedCornerShape(28.dp),
)

val BigNumber = TextStyle(fontFamily = Manrope, fontWeight = FontWeight.ExtraBold, fontSize = 30.sp)

@Composable
fun LivareoTheme(mode: ThemeMode = ThemeMode.SYSTEM, content: @Composable () -> Unit) {
    val dark = when (mode) { ThemeMode.SYSTEM -> isSystemInDarkTheme(); ThemeMode.LIGHT -> false; ThemeMode.DARK -> true }
    val status = if (dark) StatusColors(Brand.SuccessDark, Brand.WarningDark, Brand.DangerDark, Brand.Navy)
    else StatusColors(Brand.Success, Brand.Warning, Brand.Danger, Color.White)
    CompositionLocalProvider(LocalStatusColors provides status) {
        MaterialTheme(colorScheme = if (dark) Dark else Light, typography = LivareoTypography, shapes = LivareoShapes, content = content)
    }
}
