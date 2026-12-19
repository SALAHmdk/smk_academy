package com.smktech.livareo.ui.screens

import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Clear
import androidx.compose.material.icons.filled.Place
import androidx.compose.material.icons.filled.Search
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.TextField
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.lifecycle.ViewModel
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewModelScope
import com.smktech.livareo.data.remote.GeocodeCandidate
import com.smktech.livareo.data.remote.GeocodingService
import com.smktech.livareo.data.remote.GooglePlacesClient
import com.smktech.livareo.domain.parsing.FrenchText
import androidx.compose.material.icons.filled.Storefront
import kotlinx.coroutines.async
import kotlinx.coroutines.coroutineScope
import kotlinx.coroutines.launch
import com.smktech.livareo.domain.model.LatLng
import com.smktech.livareo.ui.components.tr
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.FlowPreview
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.debounce
import kotlinx.coroutines.flow.distinctUntilChanged
import kotlinx.coroutines.flow.filter
import kotlinx.coroutines.flow.launchIn
import kotlinx.coroutines.flow.mapLatest
import kotlinx.coroutines.flow.onEach
import javax.inject.Inject

data class SearchUi(val query: String = "", val loading: Boolean = false, val results: List<GeocodeCandidate> = emptyList(), val error: String? = null)

/**
 * Autocomplétion d'adresse avec anti-rebond et annulation des requêtes obsolètes.
 * Avec une clé Google Places : suggestions Google Maps en tête (commerces, entreprises,
 * enseignes, adresses), complétées par les numéros vérifiés de la Base Adresse Nationale.
 * Sans clé : chaîne gratuite (IGN, géocodeur du téléphone, OpenStreetMap).
 */
@OptIn(FlowPreview::class, kotlinx.coroutines.ExperimentalCoroutinesApi::class)
@HiltViewModel
class AddressSearchViewModel @Inject constructor(
    private val geocoding: GeocodingService,
    private val places: GooglePlacesClient,
) : ViewModel() {
    private val query = MutableStateFlow("")
    private val _ui = MutableStateFlow(SearchUi())
    val ui: StateFlow<SearchUi> = _ui
    var near: LatLng? = null
    var international = false
    /** Session de facturation Google : de la première lettre au choix d'une suggestion. */
    private var session: String? = null

    init {
        query.debounce(300).distinctUntilChanged().filter { it.length >= 3 }
            .onEach { _ui.value = _ui.value.copy(loading = true, error = null) }
            .mapLatest { q -> search(q) }
            .onEach { (results, error) -> _ui.value = _ui.value.copy(loading = false, results = results, error = error) }
            .launchIn(viewModelScope)
    }

    private suspend fun search(q: String): Pair<List<GeocodeCandidate>, String?> = coroutineScope {
        val useGoogle = places.enabled
        val google = if (useGoogle) async {
            runCatching { places.autocomplete(q, near, session ?: places.newSession().also { session = it }) }
        } else null
        val free = async {
            runCatching { geocoding.search(q, near, international, exclude = setOf(GooglePlacesClient.PROVIDER)) }
        }
        val g = google?.await()
        val f = free.await()
        val gList = g?.getOrNull().orEmpty().take(5)
        val fList = f.getOrNull().orEmpty()
        val results = if (gList.isNotEmpty()) {
            // Numéros vérifiés par la Base Adresse Nationale absents des suggestions Google.
            val extra = fList.filter { c ->
                c.type == "housenumber" && GeocodingService.coverage(q, c) >= 1.0 &&
                    gList.none { FrenchText.canonical(it.label).startsWith(FrenchText.canonical(c.label).take(12)) }
            }.take(2)
            gList + extra
        } else fList
        val fullMatch = results.any { GeocodingService.coverage(q, it) >= 1.0 }
        val error = when {
            results.isEmpty() && f.isFailure && (g == null || g.isFailure) ->
                "Recherche indisponible (hors connexion ?). Vous pouvez enregistrer l'adresse et la valider plus tard."
            g?.isFailure == true -> g.exceptionOrNull()?.message
            results.isEmpty() -> if (useGoogle) "Aucun lieu trouvé. Vérifiez l'orthographe ou placez le point sur la carte."
                else "Aucune adresse trouvée. Pour trouver aussi les commerces et entreprises comme dans Google Maps, ajoutez une clé Google Places (Réglages > Services cartographiques)."
            !fullMatch && !useGoogle ->
                "Nom introuvable dans les bases d'adresses publiques (commerce, entreprise ?). Saisissez son adresse, ou ajoutez une clé Google Places dans Réglages > Services cartographiques pour obtenir les mêmes résultats que Google Maps."
            else -> null
        }
        results to error
    }

    /** Choix d'une suggestion : une suggestion Google est d'abord résolue en position exacte. */
    fun choose(c: GeocodeCandidate, onPick: (GeocodeCandidate) -> Unit) {
        if (c.resolved) { onPick(c); clear(); return }
        viewModelScope.launch {
            _ui.value = _ui.value.copy(loading = true, error = null)
            runCatching { places.details(c, session) }
                .onSuccess { onPick(it); session = null; clear() }
                .onFailure { _ui.value = _ui.value.copy(loading = false, error = it.message ?: "Lieu indisponible") }
        }
    }

    fun onQuery(q: String) { query.value = q; _ui.value = _ui.value.copy(query = q, results = if (q.length < 3) emptyList() else _ui.value.results) }
    fun clear() { onQuery(""); _ui.value = SearchUi() }
}

/** « 850 m », « 9,7 km », « 42 km ». */
fun formatDistance(m: Int): String = when {
    m < 1000 -> "${(m / 10) * 10} m"
    m < 20_000 -> String.format(java.util.Locale.FRANCE, "%.1f km", m / 1000.0)
    else -> "${m / 1000} km"
}

@Composable
fun AddressSearchField(
    label: String,
    onPick: (GeocodeCandidate) -> Unit,
    modifier: Modifier = Modifier,
    initial: String = "",
    near: LatLng? = null,
    key: String = label,
    onTextChange: (String) -> Unit = {},
) {
    val vm: AddressSearchViewModel = hiltViewModel(key = "search-$key")
    vm.near = near
    val ui by vm.ui.collectAsStateWithLifecycle()
    val text = if (ui.query.isEmpty() && initial.isNotEmpty() && ui.results.isEmpty()) initial else ui.query
    Column(modifier.fillMaxWidth()) {
        TextField(
            colors = com.smktech.livareo.ui.components.appleFieldColors(),
            value = text, onValueChange = { vm.onQuery(it); onTextChange(it) },
            label = { Text(label) }, singleLine = true, modifier = Modifier.fillMaxWidth(), shape = MaterialTheme.shapes.medium,
            leadingIcon = { Icon(Icons.Filled.Search, null) },
            trailingIcon = {
                when {
                    ui.loading -> CircularProgressIndicator(Modifier.size(20.dp), strokeWidth = 2.dp)
                    text.isNotEmpty() -> IconButton(onClick = { vm.clear(); onTextChange("") }) { Icon(Icons.Filled.Clear, tr("Effacer", "Clear")) }
                }
            },
            supportingText = ui.error?.let { { Text(it) } },
        )
        if (ui.results.isNotEmpty()) {
            Surface(shape = MaterialTheme.shapes.large, color = com.smktech.livareo.ui.theme.LocalAppleColors.current.cell, shadowElevation = 6.dp, modifier = Modifier.fillMaxWidth().padding(top = 6.dp)) {
                Column {
                    ui.results.forEachIndexed { i, c ->
                        Row(
                            Modifier.fillMaxWidth().clickable { vm.choose(c, onPick) }.padding(horizontal = 12.dp, vertical = 10.dp),
                            verticalAlignment = Alignment.CenterVertically,
                        ) {
                            Column(Modifier.width(52.dp), horizontalAlignment = Alignment.CenterHorizontally) {
                                Icon(if (c.type == "poi") Icons.Filled.Storefront else Icons.Filled.Place, null, tint = MaterialTheme.colorScheme.primary)
                                c.distanceMeters?.let { Text(formatDistance(it), style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant, maxLines = 1) }
                            }
                            Spacer(Modifier.width(6.dp))
                            Column(Modifier.weight(1f)) {
                                Text(c.title ?: c.label, style = MaterialTheme.typography.bodyLarge, maxLines = 2)
                                Text(
                                    if (c.placeId != null) c.subtitle.orEmpty()
                                    else when (c.type) {
                                        "housenumber" -> tr("Numéro vérifié", "House number found")
                                        "street" -> tr("Voie (numéro non trouvé)", "Street only (number not found)")
                                        "locality" -> tr("Lieu-dit", "Locality")
                                        "municipality" -> tr("Commune", "Town")
                                        "poi" -> tr("Lieu ou entreprise", "Place or business")
                                        else -> c.type
                                    } + " · " + c.provider,
                                    style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant, maxLines = 2,
                                )
                            }
                        }
                        if (i < ui.results.lastIndex) com.smktech.livareo.ui.components.RowSeparator(start = 64.dp)
                    }
                    // Attribution exigée par Google pour des suggestions affichées hors d'une carte Google.
                    if (ui.results.any { it.placeId != null }) Text(
                        "Google Maps", style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant,
                        modifier = Modifier.align(Alignment.End).padding(horizontal = 12.dp, vertical = 6.dp),
                    )
                }
            }
        }
    }
}
