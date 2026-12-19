package com.smktech.livareo.ui.components

import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.RowScope
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBackIos
import androidx.compose.material.icons.automirrored.filled.KeyboardArrowRight
import androidx.compose.material.icons.filled.Error
import androidx.compose.material.icons.filled.Info
import androidx.compose.material.icons.filled.Schedule
import androidx.compose.material.icons.filled.Warning
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.LocalContentColor
import androidx.compose.material3.TextField
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.CenterAlignedTopAppBar
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.material3.TopAppBarDefaults
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.getValue
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.foundation.text.KeyboardOptions
import com.smktech.livareo.R
import com.smktech.livareo.domain.model.DeadlineRisk
import com.smktech.livareo.domain.model.StopStatus
import com.smktech.livareo.ui.theme.LocalAppleColors
import com.smktech.livareo.ui.theme.LocalStatusColors

/** Langue de l'interface (français principal, anglais secondaire). */
enum class Lang { FR, EN }

val LocalLang = staticCompositionLocalOf { Lang.FR }

/** Texte bilingue : français par défaut, anglais si la langue choisie est l'anglais. */
@Composable
fun tr(fr: String, en: String): String = if (LocalLang.current == Lang.EN) en else fr

@Composable
fun ProvideLang(lang: Lang, content: @Composable () -> Unit) = CompositionLocalProvider(LocalLang provides lang, content = content)

/** Barre de navigation iOS : titre centré 17 pt, chevron de retour sans texte, fond fondu dans la page. */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun LivareoTopBar(title: String, onBack: (() -> Unit)? = null, actions: @Composable RowScope.() -> Unit = {}) {
    CenterAlignedTopAppBar(
        title = { Text(title, maxLines = 1, overflow = TextOverflow.Ellipsis, style = MaterialTheme.typography.titleMedium) },
        navigationIcon = {
            if (onBack != null) IconButton(onClick = onBack) {
                Icon(Icons.AutoMirrored.Filled.ArrowBackIos, contentDescription = tr("Retour", "Back"), tint = MaterialTheme.colorScheme.primary, modifier = Modifier.size(22.dp))
            }
        },
        actions = actions,
        colors = TopAppBarDefaults.centerAlignedTopAppBarColors(
            containerColor = MaterialTheme.colorScheme.background,
            actionIconContentColor = MaterialTheme.colorScheme.primary,
        ),
    )
}

/** En-tête des onglets principaux : grand titre iOS (34 pt gras) aligné à gauche, logo discret à droite. */
@Composable
fun BrandTopBar(title: String, actions: @Composable RowScope.() -> Unit = {}) {
    Row(
        Modifier.fillMaxWidth().background(MaterialTheme.colorScheme.background).statusBarsPadding()
            .padding(start = 20.dp, end = 8.dp, top = 12.dp, bottom = 6.dp).semantics { heading() },
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Text(title, style = MaterialTheme.typography.headlineLarge, modifier = Modifier.weight(1f), maxLines = 1, overflow = TextOverflow.Ellipsis)
        CompositionLocalProvider(LocalContentColor provides MaterialTheme.colorScheme.primary) { actions() }
        Image(painterResource(R.drawable.livareo_logo), contentDescription = "Livaréo", modifier = Modifier.padding(start = 6.dp, end = 8.dp).size(32.dp).clip(RoundedCornerShape(8.dp)))
    }
}

/**
 * Groupe façon « liste groupée inset » iOS : titre de section au-dessus, carte blanche (noire
 * anthracite en sombre) aux coins de 16 pt, sans ombre.
 */
@Composable
fun SectionCard(modifier: Modifier = Modifier, title: String? = null, onClick: (() -> Unit)? = null, content: @Composable ColumnScope.() -> Unit) {
    val apple = LocalAppleColors.current
    Column(modifier.fillMaxWidth()) {
        if (title != null) {
            Text(
                title, style = MaterialTheme.typography.titleSmall, color = MaterialTheme.colorScheme.onBackground,
                modifier = Modifier.padding(start = 4.dp, bottom = 8.dp).semantics { heading() },
            )
        }
        val shape = MaterialTheme.shapes.large
        Column(
            Modifier.fillMaxWidth().clip(shape).background(apple.cell)
                .let { if (onClick != null) it.clickable(onClick = onClick) else it }
                .padding(16.dp),
            content = content,
        )
    }
}

@Composable
fun StatTile(label: String, value: String, modifier: Modifier = Modifier, accent: Color = MaterialTheme.colorScheme.primary, hint: String? = null) {
    Surface(modifier = modifier, shape = MaterialTheme.shapes.large, color = LocalAppleColors.current.cell) {
        Column(Modifier.padding(horizontal = 12.dp, vertical = 12.dp).semantics(mergeDescendants = true) {}) {
            Text(label, style = MaterialTheme.typography.labelMedium, color = MaterialTheme.colorScheme.onSurfaceVariant, maxLines = 1, softWrap = false, overflow = TextOverflow.Ellipsis)
            Spacer(Modifier.height(2.dp))
            Text(value, style = MaterialTheme.typography.headlineSmall, color = accent, maxLines = 1)
            if (hint != null) Text(hint, style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant, maxLines = 2)
        }
    }
}

@Composable
fun statusColor(status: StopStatus): Color {
    val c = LocalStatusColors.current
    return when {
        status == StopStatus.DELIVERED -> c.success
        status.isFailure -> c.danger
        status == StopStatus.CANCELLED -> MaterialTheme.colorScheme.outline
        status == StopStatus.IN_PROGRESS -> MaterialTheme.colorScheme.primary
        else -> MaterialTheme.colorScheme.onSurfaceVariant
    }
}

@Composable
fun StatusChip(status: StopStatus) {
    val color = statusColor(status)
    Surface(color = color.copy(alpha = 0.12f), shape = RoundedCornerShape(50)) {
        Text(status.label, color = color, style = MaterialTheme.typography.labelMedium, modifier = Modifier.padding(horizontal = 10.dp, vertical = 4.dp))
    }
}

/** Badge de risque horaire : couleur + icône + libellé explicite (jamais la couleur seule). */
@Composable
fun RiskBadge(risk: DeadlineRisk, minutes: Long?) {
    if (risk == DeadlineRisk.NONE) return
    val c = LocalStatusColors.current
    val color = if (risk == DeadlineRisk.LATE) c.danger else c.warning
    val text = if (risk == DeadlineRisk.LATE) tr("En retard", "Late") + (minutes?.let { " (${-it} min)" } ?: "")
    else tr("Échéance dans $minutes min", "Due in $minutes min")
    Surface(color = color.copy(alpha = 0.14f), shape = RoundedCornerShape(50)) {
        Row(Modifier.padding(horizontal = 10.dp, vertical = 4.dp), verticalAlignment = Alignment.CenterVertically) {
            Icon(if (risk == DeadlineRisk.LATE) Icons.Filled.Error else Icons.Filled.Schedule, null, tint = color, modifier = Modifier.size(16.dp))
            Spacer(Modifier.width(4.dp))
            Text(text, color = color, style = MaterialTheme.typography.labelMedium)
        }
    }
}

@Composable
fun InfoBanner(text: String, modifier: Modifier = Modifier, kind: BannerKind = BannerKind.INFO) {
    val c = LocalStatusColors.current
    val color = when (kind) { BannerKind.INFO -> MaterialTheme.colorScheme.primary; BannerKind.WARNING -> c.warning; BannerKind.ERROR -> c.danger }
    val icon = when (kind) { BannerKind.INFO -> Icons.Filled.Info; BannerKind.WARNING -> Icons.Filled.Warning; BannerKind.ERROR -> Icons.Filled.Error }
    Surface(modifier.fillMaxWidth(), color = color.copy(alpha = 0.10f), shape = MaterialTheme.shapes.large) {
        Row(Modifier.padding(horizontal = 14.dp, vertical = 12.dp), verticalAlignment = Alignment.Top) {
            Icon(icon, null, tint = color, modifier = Modifier.size(20.dp))
            Spacer(Modifier.width(10.dp))
            Text(text, style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onSurface)
        }
    }
}

enum class BannerKind { INFO, WARNING, ERROR }

/** Grand bouton d'action (mode livreur) : 64 dp minimum, utilisable d'une main à l'arrêt. */
@Composable
fun BigActionButton(text: String, icon: ImageVector, onClick: () -> Unit, modifier: Modifier = Modifier, container: Color = MaterialTheme.colorScheme.primary, content: Color = MaterialTheme.colorScheme.onPrimary, enabled: Boolean = true) {
    Button(
        onClick = onClick, enabled = enabled,
        modifier = modifier.heightIn(min = 64.dp),
        shape = RoundedCornerShape(16.dp),
        colors = ButtonDefaults.buttonColors(containerColor = container, contentColor = content),
        contentPadding = PaddingValues(horizontal = 16.dp, vertical = 12.dp),
    ) {
        Icon(icon, null, modifier = Modifier.size(26.dp))
        Spacer(Modifier.width(10.dp))
        Text(text, style = MaterialTheme.typography.titleMedium, maxLines = 1)
    }
}

@Composable
fun EmptyState(icon: ImageVector, title: String, message: String, modifier: Modifier = Modifier, action: (@Composable () -> Unit)? = null) {
    Column(modifier.fillMaxWidth().padding(32.dp), horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.spacedBy(10.dp)) {
        Icon(icon, null, tint = MaterialTheme.colorScheme.onSurfaceVariant.copy(alpha = 0.55f), modifier = Modifier.size(56.dp))
        Spacer(Modifier.height(2.dp))
        Text(title, style = MaterialTheme.typography.titleLarge, textAlign = TextAlign.Center)
        Text(message, style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onSurfaceVariant, textAlign = TextAlign.Center)
        Spacer(Modifier.height(4.dp))
        action?.invoke()
    }
}

/** Squelette de chargement animé. */
@Composable
fun SkeletonBlock(height: Dp, modifier: Modifier = Modifier) {
    val t = rememberInfiniteTransition(label = "skeleton")
    val a by t.animateFloat(0.35f, 0.8f, infiniteRepeatable(tween(900), RepeatMode.Reverse), label = "alpha")
    Box(modifier.fillMaxWidth().height(height).clip(MaterialTheme.shapes.medium).alpha(a).background(MaterialTheme.colorScheme.surfaceVariant)
        .semantics { contentDescription = "Chargement" })
}

@Composable
fun ConfirmDialog(title: String, text: String, confirm: String, onConfirm: () -> Unit, onDismiss: () -> Unit, destructive: Boolean = false) {
    AlertDialog(
        onDismissRequest = onDismiss,
        title = { Text(title) },
        text = { Text(text) },
        confirmButton = {
            TextButton(onClick = { onConfirm(); onDismiss() }) {
                Text(confirm, color = if (destructive) LocalStatusColors.current.danger else MaterialTheme.colorScheme.primary)
            }
        },
        dismissButton = { TextButton(onClick = onDismiss) { Text(tr("Annuler", "Cancel")) } },
    )
}

@Composable
fun LabeledField(value: String, onChange: (String) -> Unit, label: String, modifier: Modifier = Modifier, keyboard: KeyboardType = KeyboardType.Text, singleLine: Boolean = true, supporting: String? = null, isError: Boolean = false) {
    TextField(
        value = value, onValueChange = onChange, label = { Text(label) }, singleLine = singleLine,
        keyboardOptions = KeyboardOptions(keyboardType = keyboard), isError = isError,
        supportingText = supporting?.let { { Text(it) } },
        modifier = modifier.fillMaxWidth(),
        colors = appleFormFieldColors(),
    )
}

/** Ligne de réglage iOS : icône blanche sur carré arrondi teinté (29 pt), libellé 17 pt, chevron si elle navigue. */
@Composable
fun SettingRow(title: String, subtitle: String? = null, icon: ImageVector? = null, onClick: (() -> Unit)? = null, trailing: @Composable (() -> Unit)? = null, iconTint: Color = MaterialTheme.colorScheme.primary) {
    Row(
        Modifier.fillMaxWidth().heightIn(min = 48.dp).clip(MaterialTheme.shapes.small)
            .let { if (onClick != null) it.clickable(onClick = onClick) else it }.padding(vertical = 8.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        if (icon != null) {
            Box(Modifier.size(30.dp).clip(RoundedCornerShape(7.dp)).background(iconTint), contentAlignment = Alignment.Center) {
                Icon(icon, null, tint = Color.White, modifier = Modifier.size(18.dp))
            }
            Spacer(Modifier.width(14.dp))
        }
        Column(Modifier.weight(1f)) {
            Text(title, style = MaterialTheme.typography.bodyLarge)
            if (subtitle != null) Text(subtitle, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
        }
        when {
            trailing != null -> trailing()
            onClick != null -> Icon(Icons.AutoMirrored.Filled.KeyboardArrowRight, null, tint = LocalAppleColors.current.tertiaryLabel)
        }
    }
}

/** Séparateur fin, aligné sur le texte (iOS). */
@Composable
fun RowSeparator(start: Dp = 0.dp) = HorizontalDivider(Modifier.padding(start = start), thickness = 0.5.dp, color = LocalAppleColors.current.separator)

@Composable
fun StopNumber(number: Int, color: Color, modifier: Modifier = Modifier, size: Dp = 34.dp) {
    Box(modifier.size(size).clip(CircleShape).background(color), contentAlignment = Alignment.Center) {
        Text(number.toString(), color = Color.White, style = MaterialTheme.typography.labelLarge)
    }
}

fun formatKm(m: Number?): String = m?.let { "%.1f km".format(it.toDouble() / 1000.0) } ?: "—"
fun formatDuration(sec: Number?): String = sec?.toLong()?.let { s ->
    val h = s / 3600; val m = (s % 3600) / 60
    if (h > 0) "${h} h ${"%02d".format(m)}" else "$m min"
} ?: "—"

/** Action rapide iOS (Contacts, Cartes) : pastille teintée claire portant le symbole, libellé court dessous. */
@Composable
fun QuickAction(icon: ImageVector, label: String, onClick: () -> Unit, modifier: Modifier = Modifier, enabled: Boolean = true) {
    val tint = MaterialTheme.colorScheme.primary
    Column(
        modifier.clip(MaterialTheme.shapes.large).background(LocalAppleColors.current.cell)
            .clickable(enabled = enabled, role = androidx.compose.ui.semantics.Role.Button, onClick = onClick)
            .padding(vertical = 12.dp, horizontal = 2.dp).alpha(if (enabled) 1f else 0.4f),
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Box(Modifier.size(40.dp).clip(CircleShape).background(tint.copy(alpha = 0.12f)), contentAlignment = Alignment.Center) {
            Icon(icon, null, tint = tint, modifier = Modifier.size(22.dp))
        }
        Spacer(Modifier.height(6.dp))
        Text(label, style = MaterialTheme.typography.labelMedium.copy(fontSize = 12.sp, letterSpacing = (-0.1).sp), color = MaterialTheme.colorScheme.onSurface,
            maxLines = 1, softWrap = false, overflow = TextOverflow.Ellipsis)
    }
}

/** Indicateur chiffré : libellé discret au-dessus, valeur en gros caractères. */
@Composable
fun Metric(label: String, value: String, modifier: Modifier = Modifier, color: Color = MaterialTheme.colorScheme.onSurface, hint: String? = null) {
    Column(modifier.semantics(mergeDescendants = true) {}) {
        Text(label, style = MaterialTheme.typography.labelMedium, color = MaterialTheme.colorScheme.onSurfaceVariant, maxLines = 1, softWrap = false, overflow = TextOverflow.Ellipsis)
        Text(value, style = MaterialTheme.typography.headlineMedium, color = color, maxLines = 1)
        if (hint != null) Text(hint, style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant, maxLines = 1)
    }
}

/** Ligne « libellé — valeur » d'une liste groupée (valeur alignée à droite, en gris). */
@Composable
fun KeyValueRow(label: String, value: String, note: String? = null) {
    Row(Modifier.fillMaxWidth().heightIn(min = 40.dp).padding(vertical = 6.dp).semantics(mergeDescendants = true) {}, verticalAlignment = Alignment.CenterVertically) {
        Column(Modifier.weight(1f)) {
            Text(label, style = MaterialTheme.typography.bodyLarge)
            if (note != null) Text(note, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
        }
        Text(value, style = MaterialTheme.typography.bodyLarge, color = MaterialTheme.colorScheme.onSurfaceVariant)
    }
}
