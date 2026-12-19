package com.smktech.livareo.ui.components

import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.interaction.collectIsPressedAsState
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.RowScope
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.ButtonColors
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.LocalRippleConfiguration
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.TextFieldColors
import androidx.compose.material3.TextFieldDefaults
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Shape
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.unit.dp
import com.smktech.livareo.ui.theme.LocalAppleColors
import androidx.compose.material3.Button as M3Button
import androidx.compose.material3.Switch as M3Switch
import androidx.compose.material3.Slider as M3Slider
import androidx.compose.material3.SliderDefaults
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.border
import androidx.compose.foundation.selection.selectableGroup
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.selection.selectable
import androidx.compose.material3.LocalContentColor
import androidx.compose.material3.ProvideTextStyle
import androidx.compose.material3.SwitchDefaults
import androidx.compose.ui.Alignment
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.sp
import androidx.compose.material3.TextButton as M3TextButton

/*
 * Boutons au style Apple (HIG) avec la même signature que ceux de Material 3, afin que tous les
 * écrans en profitent sans réécriture :
 *  - [Button] : bouton « proéminent », gélule pleine teintée, une seule action principale par vue ;
 *  - [OutlinedButton] : bouton secondaire « gris rempli » (fond gris, libellé teinté), sans contour ;
 *  - [TextButton] : bouton simple (texte teinté).
 * Retour au toucher : léger assombrissement (opacité 70 %), jamais d'onde Material.
 */

private val Capsule = RoundedCornerShape(percent = 50)

@Composable
private fun pressAlpha(source: MutableInteractionSource): Float {
    val pressed by source.collectIsPressedAsState()
    return if (pressed) 0.7f else 1f
}

@Composable
fun Button(
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    enabled: Boolean = true,
    shape: Shape = Capsule,
    colors: ButtonColors = ButtonDefaults.buttonColors(),
    contentPadding: PaddingValues = PaddingValues(horizontal = 20.dp, vertical = 12.dp),
    textStyle: TextStyle? = null,
    content: @Composable RowScope.() -> Unit,
) {
    val source = remember { MutableInteractionSource() }
    val alpha = pressAlpha(source)
    CompositionLocalProvider(LocalRippleConfiguration provides null) {
        M3Button(
            onClick = onClick, enabled = enabled, shape = shape, colors = colors,
            elevation = null, contentPadding = contentPadding, interactionSource = source,
            modifier = modifier.heightIn(min = 48.dp).graphicsLayer { this.alpha = alpha },
            content = { if (textStyle != null) ProvideTextStyle(textStyle) { content() } else content() },
        )
    }
}

@Composable
fun OutlinedButton(
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    enabled: Boolean = true,
    shape: Shape = Capsule,
    colors: ButtonColors? = null,
    contentPadding: PaddingValues = PaddingValues(horizontal = 18.dp, vertical = 12.dp),
    content: @Composable RowScope.() -> Unit,
) {
    val label = colors?.contentColor?.takeIf { it != Color.Unspecified } ?: MaterialTheme.colorScheme.primary
    val fill = label.copy(alpha = 0.12f)
    Button(
        onClick = onClick, modifier = modifier, enabled = enabled, shape = shape,
        colors = ButtonDefaults.buttonColors(
            containerColor = fill, contentColor = label,
            disabledContainerColor = LocalAppleColors.current.fill.copy(alpha = 0.6f), disabledContentColor = MaterialTheme.colorScheme.onSurfaceVariant.copy(alpha = 0.6f),
        ),
        contentPadding = contentPadding, textStyle = MaterialTheme.typography.titleSmall, content = content,
    )
}

@Composable
fun TextButton(
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    enabled: Boolean = true,
    colors: ButtonColors = ButtonDefaults.textButtonColors(),
    content: @Composable RowScope.() -> Unit,
) {
    val source = remember { MutableInteractionSource() }
    val alpha = pressAlpha(source)
    CompositionLocalProvider(LocalRippleConfiguration provides null) {
        M3TextButton(
            onClick = onClick, enabled = enabled, colors = colors, interactionSource = source,
            modifier = modifier.graphicsLayer { this.alpha = alpha },
            content = { ProvideTextStyle(MaterialTheme.typography.titleSmall.copy(fontWeight = FontWeight.Normal, fontSize = 17.sp)) { content() } },
        )
    }
}

/** Champ de saisie iOS : fond gris rempli, coins arrondis, aucun trait de soulignement ni contour. */
@Composable
fun appleFieldColors(): TextFieldColors {
    val apple = LocalAppleColors.current
    return TextFieldDefaults.colors(
        focusedContainerColor = apple.fill, unfocusedContainerColor = apple.fill, disabledContainerColor = apple.fill.copy(alpha = 0.5f),
        errorContainerColor = MaterialTheme.colorScheme.errorContainer,
        focusedIndicatorColor = Color.Transparent, unfocusedIndicatorColor = Color.Transparent,
        disabledIndicatorColor = Color.Transparent, errorIndicatorColor = Color.Transparent,
        focusedLabelColor = MaterialTheme.colorScheme.primary, unfocusedLabelColor = apple.secondaryLabel,
    )
}

/** Champ de formulaire iOS : sans fond, trait fin de séparation, libellé persistant. */
@Composable
fun appleFormFieldColors(): TextFieldColors {
    val apple = LocalAppleColors.current
    return TextFieldDefaults.colors(
        focusedContainerColor = Color.Transparent, unfocusedContainerColor = Color.Transparent, disabledContainerColor = Color.Transparent,
        errorContainerColor = Color.Transparent,
        focusedIndicatorColor = MaterialTheme.colorScheme.primary, unfocusedIndicatorColor = apple.separator,
        disabledIndicatorColor = apple.separator, errorIndicatorColor = MaterialTheme.colorScheme.error,
        focusedLabelColor = MaterialTheme.colorScheme.primary, unfocusedLabelColor = apple.secondaryLabel,
    )
}

/** Interrupteur iOS : piste pleine sans contour, pastille blanche de taille constante. */
@Composable
fun Switch(checked: Boolean, onCheckedChange: ((Boolean) -> Unit)?, modifier: Modifier = Modifier, enabled: Boolean = true) {
    val apple = LocalAppleColors.current
    CompositionLocalProvider(LocalRippleConfiguration provides null) {
        M3Switch(
            checked = checked, onCheckedChange = onCheckedChange, modifier = modifier, enabled = enabled,
            thumbContent = { Box(Modifier.size(1.dp)) }, // pastille pleine taille dans les deux états
            colors = SwitchDefaults.colors(
                checkedThumbColor = Color.White, checkedTrackColor = MaterialTheme.colorScheme.primary, checkedBorderColor = Color.Transparent,
                uncheckedThumbColor = Color.White, uncheckedTrackColor = apple.fill, uncheckedBorderColor = Color.Transparent,
                disabledCheckedTrackColor = MaterialTheme.colorScheme.primary.copy(alpha = 0.4f), disabledUncheckedTrackColor = apple.fill.copy(alpha = 0.5f),
                disabledCheckedThumbColor = Color.White, disabledUncheckedThumbColor = Color.White,
            ),
        )
    }
}

/**
 * Pastille de choix (remplace la puce Material) : sélectionnée = gélule pleine teintée,
 * sinon fond gris ; aucune bordure. Un rôle « case d'option » est exposé à l'accessibilité.
 */
@Composable
fun FilterChip(
    selected: Boolean,
    onClick: () -> Unit,
    label: @Composable () -> Unit,
    modifier: Modifier = Modifier,
    enabled: Boolean = true,
    leadingIcon: (@Composable () -> Unit)? = null,
) {
    val apple = LocalAppleColors.current
    val container = if (selected) MaterialTheme.colorScheme.primary else apple.fill
    val contentColor = if (selected) MaterialTheme.colorScheme.onPrimary else MaterialTheme.colorScheme.onSurface
    Row(
        modifier.heightIn(min = 36.dp).clip(Capsule).background(container)
            .selectable(selected = selected, enabled = enabled, role = Role.RadioButton, onClick = onClick)
            .padding(horizontal = 14.dp, vertical = 7.dp)
            .graphicsLayer { alpha = if (enabled) 1f else 0.5f },
        verticalAlignment = Alignment.CenterVertically,
    ) {
        CompositionLocalProvider(LocalContentColor provides contentColor) {
            ProvideTextStyle(MaterialTheme.typography.bodyMedium.copy(fontWeight = if (selected) FontWeight.SemiBold else FontWeight.Normal)) {
                if (leadingIcon != null) { Box(Modifier.size(18.dp)) { leadingIcon() }; Spacer(Modifier.width(6.dp)) }
                label()
            }
        }
    }
}

/** Raccourci d'action : gélule teintée claire, icône et libellé teintés. */
@Composable
fun AssistChip(
    onClick: () -> Unit,
    label: @Composable () -> Unit,
    modifier: Modifier = Modifier,
    enabled: Boolean = true,
    leadingIcon: (@Composable () -> Unit)? = null,
) {
    val tint = MaterialTheme.colorScheme.primary
    Row(
        modifier.heightIn(min = 40.dp).clip(Capsule).background(tint.copy(alpha = 0.12f))
            .clickable(enabled = enabled, role = Role.Button, onClick = onClick)
            .padding(horizontal = 14.dp, vertical = 8.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        CompositionLocalProvider(LocalContentColor provides tint) {
            ProvideTextStyle(MaterialTheme.typography.titleSmall) {
                if (leadingIcon != null) { Box(Modifier.size(20.dp), contentAlignment = Alignment.Center) { leadingIcon() }; Spacer(Modifier.width(6.dp)) }
                label()
            }
        }
    }
}

/** Bouton flottant : gélule pleine teintée (action principale de l'écran). */
@Composable
fun ExtendedFloatingActionButton(
    onClick: () -> Unit,
    icon: @Composable () -> Unit,
    text: @Composable () -> Unit,
    modifier: Modifier = Modifier,
) {
    Button(
        onClick = onClick, modifier = modifier.heightIn(min = 54.dp)
            .shadow(10.dp, Capsule, ambientColor = Color.Black.copy(alpha = 0.12f), spotColor = Color.Black.copy(alpha = 0.18f)),
        contentPadding = PaddingValues(horizontal = 22.dp, vertical = 14.dp),
    ) { icon(); Spacer(Modifier.width(8.dp)); text() }
}

/** Curseur iOS : piste fine de 4 pt, pastille blanche ronde et ombrée, sans graduations visibles. */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun Slider(
    value: Float,
    onValueChange: (Float) -> Unit,
    modifier: Modifier = Modifier,
    enabled: Boolean = true,
    valueRange: ClosedFloatingPointRange<Float> = 0f..1f,
    steps: Int = 0,
    onValueChangeFinished: (() -> Unit)? = null,
) {
    val colors = SliderDefaults.colors(
        activeTrackColor = MaterialTheme.colorScheme.primary, inactiveTrackColor = LocalAppleColors.current.fill,
        activeTickColor = Color.Transparent, inactiveTickColor = Color.Transparent,
    )
    M3Slider(
        value = value, onValueChange = onValueChange, modifier = modifier, enabled = enabled,
        valueRange = valueRange, steps = steps, onValueChangeFinished = onValueChangeFinished, colors = colors,
        thumb = {
            Box(Modifier.size(28.dp).shadow(4.dp, CircleShape, ambientColor = Color.Black.copy(alpha = 0.2f), spotColor = Color.Black.copy(alpha = 0.25f))
                .clip(CircleShape).background(Color.White).border(0.5.dp, Color.Black.copy(alpha = 0.12f), CircleShape))
        },
        track = { state ->
            SliderDefaults.Track(
                sliderState = state, modifier = Modifier.height(4.dp), colors = colors, enabled = enabled,
                thumbTrackGapSize = 0.dp, drawStopIndicator = null, drawTick = { _, _ -> }, trackInsideCornerSize = 2.dp,
            )
        },
    )
}

/**
 * Contrôle segmenté iOS (2 à 5 segments de même largeur) : piste grise, segment choisi en relief.
 * Pour basculer entre des vues proches d'un même écran (jamais entre sections de l'application).
 */
@Composable
fun SegmentedControl(options: List<String>, selected: Int, onSelect: (Int) -> Unit, modifier: Modifier = Modifier) {
    val apple = LocalAppleColors.current
    val shape = RoundedCornerShape(9.dp)
    Row(modifier.fillMaxWidth().height(36.dp).clip(shape).background(apple.fill).padding(2.dp).selectableGroup()) {
        options.forEachIndexed { i, label ->
            val active = i == selected
            Box(
                Modifier.weight(1f).fillMaxHeight()
                    .then(if (active) Modifier.shadow(2.dp, RoundedCornerShape(7.dp), ambientColor = Color.Black.copy(alpha = 0.08f), spotColor = Color.Black.copy(alpha = 0.12f)) else Modifier)
                    .clip(RoundedCornerShape(7.dp)).background(if (active) apple.segment else Color.Transparent)
                    .selectable(selected = active, role = Role.Tab, onClick = { onSelect(i) }),
                contentAlignment = Alignment.Center,
            ) {
                androidx.compose.material3.Text(
                    label, style = MaterialTheme.typography.labelMedium.copy(fontWeight = if (active) FontWeight.SemiBold else FontWeight.Medium),
                    color = MaterialTheme.colorScheme.onSurface, maxLines = 1,
                )
            }
        }
    }
}
