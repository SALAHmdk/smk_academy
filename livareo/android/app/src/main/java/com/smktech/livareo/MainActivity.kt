package com.smktech.livareo

import android.app.LocaleManager
import android.content.Intent
import android.net.Uri
import android.os.Build
import android.os.Bundle
import android.os.LocaleList
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.activity.viewModels
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.core.content.IntentCompat
import androidx.core.splashscreen.SplashScreen.Companion.installSplashScreen
import androidx.lifecycle.ViewModel
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewModelScope
import com.smktech.livareo.data.repo.AppLanguage
import com.smktech.livareo.data.repo.AppSettings
import com.smktech.livareo.data.repo.SettingsRepository
import com.smktech.livareo.platform.Haptics
import com.smktech.livareo.platform.Speaker
import com.smktech.livareo.ui.components.Lang
import com.smktech.livareo.ui.components.ProvideLang
import com.smktech.livareo.ui.navigation.LivareoNavHost
import com.smktech.livareo.ui.navigation.ShareInbox
import com.smktech.livareo.ui.screens.BrandSplash
import com.smktech.livareo.ui.screens.OnboardingScreen
import com.smktech.livareo.ui.theme.LivareoTheme
import dagger.hilt.android.AndroidEntryPoint
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.map
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch
import java.util.Locale
import javax.inject.Inject

@HiltViewModel
class MainViewModel @Inject constructor(
    private val repo: SettingsRepository,
    speaker: Speaker,
    haptics: Haptics,
) : ViewModel() {
    val settings: StateFlow<AppSettings?> = repo.settings.map { s ->
        speaker.enabled = s.voiceEnabled && !s.silentMode
        speaker.rate = s.voiceRate
        speaker.locale = if (s.language == AppLanguage.EN) Locale.UK else Locale.FRANCE
        haptics.enabled = s.haptics
        s
    }.stateIn(viewModelScope, SharingStarted.Eagerly, null)

    fun finishOnboarding() = viewModelScope.launch { repo.update { it.copy(onboardingDone = true, lastSeenVersionCode = BuildConfig.VERSION_CODE) } }
}

@AndroidEntryPoint
class MainActivity : ComponentActivity() {
    private val vm: MainViewModel by viewModels()

    override fun onCreate(savedInstanceState: Bundle?) {
        val splash = installSplashScreen()
        super.onCreate(savedInstanceState)
        splash.setKeepOnScreenCondition { vm.settings.value == null }
        enableEdgeToEdge()
        handleShare(intent)
        setContent {
            val settings by vm.settings.collectAsStateWithLifecycle()
            val s = settings ?: return@setContent
            var showBrand by rememberSaveable { mutableStateOf(savedInstanceState == null) }
            val lang = remember(s.language) {
                when (s.language) {
                    AppLanguage.EN -> Lang.EN
                    AppLanguage.FR -> Lang.FR
                    AppLanguage.SYSTEM -> if (Locale.getDefault().language == "en") Lang.EN else Lang.FR
                }
            }
            androidx.compose.runtime.LaunchedEffect(s.language) { applyLocale(s.language) }
            ProvideLang(lang) {
                LivareoTheme(s.theme) {
                    when {
                        showBrand -> BrandSplash { showBrand = false }
                        !s.onboardingDone -> OnboardingScreen { vm.finishOnboarding() }
                        else -> LivareoNavHost()
                    }
                }
            }
        }
    }

    override fun onNewIntent(intent: Intent) {
        super.onNewIntent(intent)
        handleShare(intent)
    }

    /** Langue de l'application (Android 13+ : réglage par application du système). */
    private fun applyLocale(language: AppLanguage) {
        if (Build.VERSION.SDK_INT >= 33) {
            val lm = getSystemService(LocaleManager::class.java)
            val wanted = language.tag?.let { LocaleList.forLanguageTags(it) } ?: LocaleList.getEmptyLocaleList()
            if (lm.applicationLocales != wanted) lm.applicationLocales = wanted
        }
    }

    private fun handleShare(intent: Intent?) {
        intent ?: return
        when (intent.action) {
            Intent.ACTION_SEND -> {
                IntentCompat.getParcelableExtra(intent, Intent.EXTRA_STREAM, Uri::class.java)?.let { ShareInbox.uris.value = listOf(it) }
                    ?: intent.getStringExtra(Intent.EXTRA_TEXT)?.let { ShareInbox.text.value = it }
            }
            Intent.ACTION_SEND_MULTIPLE -> {
                IntentCompat.getParcelableArrayListExtra(intent, Intent.EXTRA_STREAM, Uri::class.java)?.let { ShareInbox.uris.value = it }
            }
        }
    }
}
