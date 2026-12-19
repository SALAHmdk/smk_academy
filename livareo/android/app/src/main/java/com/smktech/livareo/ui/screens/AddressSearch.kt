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

/** Autocomplétion d'adresse avec anti-rebond (350 ms) et annulation des requêtes obsolètes. */
@OptIn(FlowPreview::class, kotlinx.coroutines.ExperimentalCoroutinesApi::class)
@HiltViewModel
class AddressSearchViewModel @Inject constructor(private val geocoding: GeocodingService) : ViewModel() {
    private val query = MutableStateFlow("")
    private val _ui = MutableStateFlow(SearchUi())
    val ui: StateFlow<SearchUi> = _ui
    var near: LatLng? = null
    var international = false

    init {
        query.debounce(350).distinctUntilChanged().filter { it.length >= 3 }
            .onEach { _ui.value = _ui.value.copy(loading = true, error = null) }
            .mapLatest { q -> runCatching { geocoding.search(q, near, international) } }
            .onEach { r ->
                _ui.value = r.fold(
                    { _ui.value.copy(loading = false, results = it, error = if (it.isEmpty()) "Aucune adresse trouvée, même sans étage ni bâtiment. Vérifiez la ville ou placez le point sur la carte." else null) },
                    { _ui.value.copy(loading = false, results = emptyList(), error = "Recherche indisponible (hors connexion ?). Vous pouvez enregistrer l'adresse et la valider plus tard.") },
                )
            }.launchIn(viewModelScope)
    }

    fun onQuery(q: String) { query.value = q; _ui.value = _ui.value.copy(query = q, results = if (q.length < 3) emptyList() else _ui.value.results) }
    fun clear() { onQuery(""); _ui.value = SearchUi() }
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
                            Modifier.fillMaxWidth().clickable { onPick(c); vm.clear() }.padding(12.dp),
                            verticalAlignment = Alignment.CenterVertically,
                        ) {
                            Icon(Icons.Filled.Place, null, tint = MaterialTheme.colorScheme.primary)
                            Spacer(Modifier.width(10.dp))
                            Column(Modifier.weight(1f)) {
                                Text(c.label, style = MaterialTheme.typography.bodyLarge)
                                Text(
                                    when (c.type) {
                                        "housenumber" -> tr("Numéro vérifié", "House number found")
                                        "street" -> tr("Voie (numéro non trouvé)", "Street only (number not found)")
                                        "locality" -> tr("Lieu-dit", "Locality")
                                        "municipality" -> tr("Commune", "Town")
                                        "poi" -> tr("Lieu ou entreprise", "Place or business")
                                        else -> c.type
                                    } + " · " + c.provider,
                                    style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant,
                                )
                            }
                        }
                        if (i < ui.results.lastIndex) com.smktech.livareo.ui.components.RowSeparator(start = 46.dp)
                    }
                }
            }
        }
    }
}
