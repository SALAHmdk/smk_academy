package com.smktech.livareo.ui.screens

import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.pager.HorizontalPager
import androidx.compose.foundation.pager.rememberPagerState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.AltRoute
import androidx.compose.material.icons.filled.DocumentScanner
import androidx.compose.material.icons.filled.LocalShipping
import androidx.compose.material.icons.filled.Lock
import com.smktech.livareo.ui.components.Button
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import com.smktech.livareo.ui.components.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.scale
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import com.smktech.livareo.R
import com.smktech.livareo.ui.components.tr
import com.smktech.livareo.ui.theme.Brand
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

/** Écran 1 : Livaréo by SMKTECH (court, une seule fois par lancement). */
@Composable
fun BrandSplash(onDone: () -> Unit) {
    val anim = remember { Animatable(0f) }
    LaunchedEffect(Unit) {
        anim.animateTo(1f, tween(450))
        delay(650)
        onDone()
    }
    Box(Modifier.fillMaxSize().background(Brand.Navy), contentAlignment = Alignment.Center) {
        Column(horizontalAlignment = Alignment.CenterHorizontally, modifier = Modifier.alpha(anim.value)) {
            Image(
                painterResource(R.drawable.livareo_logo), contentDescription = "Logo Livaréo",
                modifier = Modifier.size(132.dp).scale(0.9f + 0.1f * anim.value),
            )
            Spacer(Modifier.height(18.dp))
            Text("Livaréo", style = MaterialTheme.typography.displaySmall, color = Color.White)
            Text(stringResource(R.string.slogan), style = MaterialTheme.typography.titleMedium, color = Brand.Turquoise)
        }
        Column(
            Modifier.align(Alignment.BottomCenter).navigationBarsPadding().padding(bottom = 36.dp).alpha(anim.value),
            horizontalAlignment = Alignment.CenterHorizontally,
        ) {
            Text("by", color = Color.White.copy(alpha = 0.7f), style = MaterialTheme.typography.labelMedium)
            Spacer(Modifier.height(6.dp))
            SmktechLogo(Modifier.width(170.dp))
        }
    }
}

/** Logo officiel SMKTECH, présenté sur une carte claire pour respecter son fond d'origine. */
@Composable
fun SmktechLogo(modifier: Modifier = Modifier) {
    Surface(modifier, shape = RoundedCornerShape(14.dp), color = Color(0xFFF7F7F7)) {
        Image(painterResource(R.drawable.smktech_logo), contentDescription = "Logo SMKTECH", modifier = Modifier.padding(horizontal = 6.dp))
    }
}

private data class Page(val icon: ImageVector, val titleFr: String, val titleEn: String, val textFr: String, val textEn: String)

/** Écran 2 : présentation courte et facultative. */
@Composable
fun OnboardingScreen(onFinish: () -> Unit) {
    val pages = listOf(
        Page(Icons.Filled.AltRoute, "Des tournées optimisées", "Optimised routes",
            "Livaréo calcule l'ordre de passage sur le réseau routier en respectant vos créneaux, priorités et pauses.",
            "Livaréo orders your stops on the real road network while respecting time windows, priorities and breaks."),
        Page(Icons.Filled.DocumentScanner, "Ajout express", "Fast entry",
            "Dictez une adresse, photographiez une étiquette ou importez un fichier CSV/Excel. Vous validez toujours avant l'ajout.",
            "Dictate an address, photograph a label or import a CSV/Excel file. You always confirm before anything is added."),
        Page(Icons.Filled.LocalShipping, "Mode livreur", "Driver mode",
            "Un écran épuré, de grands boutons et la navigation vers Google Maps ou Waze. Les preuves de livraison restent sur votre téléphone.",
            "A clean screen, large buttons and navigation through Google Maps or Waze. Proofs of delivery stay on your phone."),
        Page(Icons.Filled.Lock, "Vos données vous appartiennent", "Your data stays yours",
            "Mode local sans compte, aucun suivi caché. La localisation, le micro et la caméra ne sont demandés qu'au moment utile.",
            "Local mode without an account, no hidden tracking. Location, microphone and camera are only requested when needed."),
    )
    val pager = rememberPagerState { pages.size }
    val scope = rememberCoroutineScope()
    Column(Modifier.fillMaxSize().background(MaterialTheme.colorScheme.background).statusBarsPadding().navigationBarsPadding().padding(24.dp)) {
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween, verticalAlignment = Alignment.CenterVertically) {
            Image(painterResource(R.drawable.livareo_logo), null, Modifier.size(40.dp).clip(RoundedCornerShape(10.dp)))
            TextButton(onClick = onFinish) { Text(tr("Passer", "Skip")) }
        }
        HorizontalPager(pager, Modifier.weight(1f)) { i ->
            val p = pages[i]
            Column(Modifier.fillMaxSize(), horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.Center) {
                Box(Modifier.size(120.dp).clip(CircleShape).background(MaterialTheme.colorScheme.primaryContainer), contentAlignment = Alignment.Center) {
                    Icon(p.icon, null, Modifier.size(60.dp), tint = MaterialTheme.colorScheme.primary)
                }
                Spacer(Modifier.height(28.dp))
                Text(tr(p.titleFr, p.titleEn), style = MaterialTheme.typography.headlineSmall, textAlign = TextAlign.Center)
                Spacer(Modifier.height(12.dp))
                Text(tr(p.textFr, p.textEn), style = MaterialTheme.typography.bodyLarge, textAlign = TextAlign.Center, color = MaterialTheme.colorScheme.onSurfaceVariant)
            }
        }
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.Center) {
            repeat(pages.size) { i ->
                Box(Modifier.padding(4.dp).size(if (pager.currentPage == i) 22.dp else 8.dp, 8.dp).clip(CircleShape)
                    .background(if (pager.currentPage == i) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.outlineVariant))
            }
        }
        Spacer(Modifier.height(20.dp))
        Button(
            onClick = { if (pager.currentPage == pages.lastIndex) onFinish() else scope.launch { pager.animateScrollToPage(pager.currentPage + 1) } },
            modifier = Modifier.fillMaxWidth().height(56.dp), shape = MaterialTheme.shapes.large,
        ) { Text(if (pager.currentPage == pages.lastIndex) tr("Commencer", "Get started") else tr("Suivant", "Next")) }
    }
}
