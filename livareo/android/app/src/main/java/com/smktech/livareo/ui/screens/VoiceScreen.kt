package com.smktech.livareo.ui.screens

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.Send
import androidx.compose.material.icons.filled.Mic
import androidx.compose.material.icons.filled.Stop
import com.smktech.livareo.ui.components.Button
import androidx.compose.material3.FilledIconButton
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.IconButtonDefaults
import androidx.compose.material3.MaterialTheme
import com.smktech.livareo.ui.components.OutlinedButton
import androidx.compose.material3.TextField
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import com.smktech.livareo.ui.components.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.lifecycle.ViewModel
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewModelScope
import androidx.navigation.NavHostController
import com.smktech.livareo.data.db.StopEntity
import com.smktech.livareo.data.db.toLocalTimeText
import com.smktech.livareo.data.remote.GeocodeCandidate
import com.smktech.livareo.data.remote.GeocodingService
import com.smktech.livareo.data.repo.SettingsRepository
import com.smktech.livareo.data.repo.TourRepository
import com.smktech.livareo.domain.model.TourStatus
import com.smktech.livareo.domain.parsing.StopDraft
import com.smktech.livareo.domain.parsing.VoiceCommand
import com.smktech.livareo.domain.parsing.VoiceCommandParser
import com.smktech.livareo.platform.Speaker
import com.smktech.livareo.platform.SpeechInput
import com.smktech.livareo.platform.SpeechState
import com.smktech.livareo.ui.components.BannerKind
import com.smktech.livareo.ui.components.InfoBanner
import com.smktech.livareo.ui.components.LivareoTopBar
import com.smktech.livareo.ui.components.SectionCard
import com.smktech.livareo.ui.components.tr
import com.smktech.livareo.ui.navigation.Routes
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.launch
import javax.inject.Inject

data class PendingVoiceStop(val draft: StopDraft, val candidates: List<GeocodeCandidate>, val chosen: GeocodeCandidate?, val message: String?)

@HiltViewModel
class VoiceViewModel @Inject constructor(
    private val repo: TourRepository,
    private val geocoding: GeocodingService,
    private val speaker: Speaker,
    private val settings: SettingsRepository,
) : ViewModel() {
    val pending = MutableStateFlow<PendingVoiceStop?>(null)
    val reply = MutableStateFlow<String?>(null)
    val busy = MutableStateFlow(false)
    private var lastAddedId: String? = null
    var reoptimizeRequested = MutableStateFlow(false)

    fun handle(tourId: String, text: String) = viewModelScope.launch {
        reply.value = null
        val tw = repo.getTour(tourId)
        val next = tw?.ordered?.firstOrNull { !it.status.isFinal }
        when (val cmd = VoiceCommandParser.parse(text)) {
            is VoiceCommand.AddStop -> {
                busy.value = true
                val verdict = runCatching { geocoding.verify(cmd.draft.addressQuery) }.getOrNull()
                busy.value = false
                // Toujours une confirmation : l'adresse dictée n'est jamais ajoutée sans validation.
                pending.value = PendingVoiceStop(cmd.draft, verdict?.candidates.orEmpty(), verdict?.confident,
                    verdict?.message ?: if (verdict == null) "Hors connexion : l'adresse sera enregistrée à valider plus tard." else null)
            }
            is VoiceCommand.AddNote -> {
                val target = lastAddedId?.let { repo.getStop(it) } ?: next
                if (target == null) say("Aucune livraison à laquelle ajouter la note.")
                else {
                    val d = cmd.draft
                    repo.saveStop(target.copy(
                        building = d.building ?: target.building, floor = d.floor ?: target.floor, apartment = d.apartment ?: target.apartment,
                        accessCode = d.accessCode ?: target.accessCode,
                        instructions = listOfNotNull(target.instructions, cmd.note).joinToString(" — "),
                    ), "Note vocale")
                    say("Note ajoutée à ${target.title}.")
                }
            }
            VoiceCommand.NextDelivery -> say(next?.let { describeNext(it) } ?: "Il n'y a plus de livraison à effectuer.")
            VoiceCommand.RemainingCount -> say("Il reste ${tw?.remaining ?: 0} livraison(s) sur ${tw?.total ?: 0}.")
            VoiceCommand.RepeatAddress -> say(next?.let { "${it.addressLine}, ${it.city.orEmpty()}" } ?: "Aucune adresse en cours.")
            VoiceCommand.PauseTour -> { repo.setStatus(tourId, TourStatus.PAUSED); say("Tournée mise en pause.") }
            VoiceCommand.ResumeTour -> { repo.setStatus(tourId, TourStatus.IN_PROGRESS); say("Tournée reprise.") }
            VoiceCommand.Reoptimize -> { say("Je prépare la réoptimisation. Vérifiez les changements avant de valider."); reoptimizeRequested.value = true }
            is VoiceCommand.Unknown -> say("Je n'ai pas compris la commande. Exemple : « Ajoute 25 rue de la République à Montreuil, avant 11 heures, deux colis ».")
        }
    }

    private fun describeNext(s: StopEntity): String = buildString {
        append("Prochaine livraison : ${s.addressLine}")
        s.city?.let { append(", $it") }
        s.etaEpoch?.let { append(". Arrivée estimée ${it.toLocalTimeText()}") }
        append(". ${s.parcelCount} colis.")
    }

    private fun say(text: String) { reply.value = text; speaker.speak(text) }

    fun choose(c: GeocodeCandidate) { pending.value = pending.value?.copy(chosen = c) }

    fun confirm(tourId: String) = viewModelScope.launch {
        val p = pending.value ?: return@launch
        val stop = p.draft.toStop(tourId, p.chosen, settings.current().defaultServiceMin)
        lastAddedId = repo.saveStop(stop, "Ajout vocal")
        pending.value = null
        say("Adresse ajoutée.")
    }

    fun cancel() { pending.value = null }
}

/** Écran 7 : ajout et commandes vocales (écoute uniquement sur appui). */
@Composable
fun VoiceScreen(tourId: String, nav: NavHostController, vm: VoiceViewModel = hiltViewModel()) {
    val context = LocalContext.current
    val speech = remember { SpeechInput(context) }
    val state by speech.state.collectAsStateWithLifecycle()
    val pending by vm.pending.collectAsStateWithLifecycle()
    val reply by vm.reply.collectAsStateWithLifecycle()
    val busy by vm.busy.collectAsStateWithLifecycle()
    val reoptimize by vm.reoptimizeRequested.collectAsStateWithLifecycle()
    var typed by remember { mutableStateOf("") }
    var preferOffline by remember { mutableStateOf(true) }
    LaunchedEffect(Unit) { preferOffline = true }
    DisposableEffect(Unit) { onDispose { speech.stop() } }
    LaunchedEffect(state) { (state as? SpeechState.Result)?.let { vm.handle(tourId, it.text) } }
    LaunchedEffect(reoptimize) { if (reoptimize) { vm.reoptimizeRequested.value = false; nav.navigate(Routes.Optimize(tourId)) } }
    val micPerm = rememberPermissionLauncher(android.Manifest.permission.RECORD_AUDIO) { granted ->
        if (granted) speech.start(preferOffline)
    }
    Scaffold(topBar = { LivareoTopBar(tr("Dictée vocale", "Voice input"), onBack = { nav.popBackStack() }) }) { pad ->
        Column(Modifier.padding(pad).verticalScroll(rememberScrollState()).padding(16.dp), horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.spacedBy(14.dp)) {
            if (!speech.isAvailable) InfoBanner(tr("La reconnaissance vocale n'est pas disponible sur cet appareil. Tapez votre commande ci-dessous.", "Speech recognition is unavailable on this device. Type your command below."), kind = BannerKind.WARNING)
            val listening = state is SpeechState.Listening || state is SpeechState.Partial
            FilledIconButton(
                onClick = { if (listening) speech.stop().also { speech.reset() } else micPerm() },
                modifier = Modifier.size(120.dp), shape = CircleShape, enabled = speech.isAvailable,
                colors = IconButtonDefaults.filledIconButtonColors(containerColor = if (listening) MaterialTheme.colorScheme.error else MaterialTheme.colorScheme.primary),
            ) { Icon(if (listening) Icons.Filled.Stop else Icons.Filled.Mic, if (listening) tr("Arrêter l'écoute", "Stop listening") else tr("Parler", "Speak"), Modifier.size(56.dp)) }
            Text(
                when (val s = state) {
                    SpeechState.Idle -> tr("Appuyez puis parlez. Le micro s'arrête tout seul.", "Tap and speak. The microphone stops automatically.")
                    SpeechState.Listening -> tr("Je vous écoute…", "Listening…")
                    is SpeechState.Partial -> s.text
                    is SpeechState.Result -> "« ${s.text} »"
                    is SpeechState.Error -> s.message
                },
                style = MaterialTheme.typography.titleMedium,
            )
            (state as? SpeechState.Result)?.alternatives?.takeIf { it.isNotEmpty() }?.let { alts ->
                Text(tr("Autres interprétations :", "Other interpretations:"), style = MaterialTheme.typography.labelMedium)
                alts.forEach { a -> TextButton(onClick = { vm.handle(tourId, a) }) { Text(a) } }
            }
            Row(verticalAlignment = Alignment.CenterVertically) {
                TextField(typed, { typed = it }, Modifier.weight(1f), label = { Text(tr("Ou tapez une commande", "Or type a command")) }, shape = MaterialTheme.shapes.medium, colors = com.smktech.livareo.ui.components.appleFieldColors())
                IconButton(onClick = { if (typed.isNotBlank()) { vm.handle(tourId, typed); typed = "" } }) { Icon(Icons.AutoMirrored.Filled.Send, tr("Envoyer", "Send")) }
            }
            if (busy) androidx.compose.material3.LinearProgressIndicator(Modifier.fillMaxWidth())
            reply?.let { InfoBanner(it) }
            pending?.let { p ->
                SectionCard(title = tr("Confirmer l'ajout", "Confirm")) {
                    val d = p.draft
                    Text(d.addressQuery.ifBlank { tr("(adresse incomplète)", "(incomplete address)") }, style = MaterialTheme.typography.titleSmall)
                    listOfNotNull(
                        d.windowKind.takeIf { it != com.smktech.livareo.domain.model.TimeWindowKind.NONE }?.let {
                            com.smktech.livareo.domain.model.TimeWindow(it, d.windowStartMin, d.windowEndMin, d.windowHard).describe()
                        },
                        d.parcelCount?.let { "$it colis" }, d.priority.takeIf { it != com.smktech.livareo.domain.model.Priority.NORMAL }?.label,
                        d.building?.let { "Bât. $it" }, d.floor?.let { "Étage $it" }, d.instructions,
                    ).forEach { Text("• $it") }
                    d.uncertainties.forEach { Text("⚠ $it", color = com.smktech.livareo.ui.theme.LocalStatusColors.current.warning) }
                    p.message?.let { Spacer(Modifier.height(6.dp)); InfoBanner(it, kind = BannerKind.WARNING) }
                    p.candidates.forEach { c ->
                        val selected = p.chosen == c
                        TextButton(onClick = { vm.choose(c) }) { Text((if (selected) "✓ " else "") + c.label) }
                    }
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        OutlinedButton(onClick = { vm.cancel() }, Modifier.weight(1f)) { Text(tr("Annuler", "Cancel")) }
                        Button(onClick = { vm.confirm(tourId) }, Modifier.weight(1f)) {
                            Text(if (p.chosen != null) tr("Ajouter", "Add") else tr("Ajouter (à valider)", "Add (to validate)"))
                        }
                    }
                }
            }
            SectionCard(title = tr("Exemples de commandes", "Example commands")) {
                listOf(
                    "Ajoute 25 rue de la République à Montreuil, livraison avant 11 heures, deux colis",
                    "Ajoute une note, bâtiment B, troisième étage",
                    "Quelle est ma prochaine livraison ?", "Combien de livraisons me reste-t-il ?",
                    "Répète l'adresse", "Mets la tournée en pause", "Réoptimise ma tournée",
                ).forEach { Text("« $it »", style = MaterialTheme.typography.bodySmall) }
                Text(tr("L'analyse des commandes se fait sur le téléphone. La reconnaissance hors ligne est utilisée si le pack de langue est installé.", "Commands are parsed on the phone. Offline recognition is used when the language pack is installed."),
                    style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
            }
        }
    }
}
