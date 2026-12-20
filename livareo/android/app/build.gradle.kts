import java.util.Properties

plugins {
    alias(libs.plugins.android.application)
    alias(libs.plugins.kotlin.android)
    alias(libs.plugins.kotlin.compose)
    alias(libs.plugins.kotlin.serialization)
    alias(libs.plugins.ksp)
    alias(libs.plugins.hilt)
}

// Signature de production : keystore.properties (non versionné) ou variables d'environnement CI.
// Sans clé de production, la variante release est signée avec la clé debug locale : APK de test uniquement.
val keystoreProps = Properties().apply {
    val f = rootProject.file("keystore.properties")
    if (f.exists()) f.inputStream().use { load(it) }
}
fun signingValue(key: String, env: String): String? = keystoreProps.getProperty(key) ?: System.getenv(env)
val hasProductionKey = signingValue("storeFile", "LIVAREO_KEYSTORE_FILE") != null

android {
    namespace = "com.smktech.livareo"
    compileSdk = 36

    defaultConfig {
        applicationId = "com.smktech.livareo"
        minSdk = 26
        targetSdk = 36
        versionCode = 5
        versionName = "1.4.0"
        testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"
        vectorDrawables.useSupportLibrary = true
        // Téléphones ARM 64/32 bits + x86_64 (émulateurs) ; x86 32 bits exclu (aucun appareil actuel).
        ndk { abiFilters += listOf("arm64-v8a", "armeabi-v7a", "x86_64") }

        // Points d'accès par défaut, modifiables dans Paramètres > Services.
        buildConfigField("String", "IGN_GEOCODING_URL", "\"https://data.geopf.fr/geocodage/\"")
        // Serveur de démonstration OSRM : tests uniquement, à remplacer par le serveur SMKTECH.
        buildConfigField("String", "DEFAULT_OSRM_URL", "\"https://router.project-osrm.org/\"")
        // OpenFreeMap : tuiles OpenStreetMap gratuites, usage commercial autorisé, sans clé.
        buildConfigField("String", "DEFAULT_MAP_STYLE", "\"https://tiles.openfreemap.org/styles/liberty\"")
        // Clé Google Places facultative fournie à la compilation (sinon saisie dans les réglages de l'application).
        val placesKey = (project.findProperty("livareo.placesApiKey") as String?) ?: System.getenv("LIVAREO_PLACES_API_KEY") ?: ""
        buildConfigField("String", "PLACES_API_KEY", "\"$placesKey\"")
        // Imagerie aérienne IGN (BD ORTHO®, ~20 cm) : Licence Ouverte Etalab 2.0, gratuite, sans clé, usage commercial autorisé.
        buildConfigField("String", "DEFAULT_SATELLITE_TILES", "\"https://data.geopf.fr/wmts?SERVICE=WMTS&REQUEST=GetTile&VERSION=1.0.0&LAYER=ORTHOIMAGERY.ORTHOPHOTOS&STYLE=normal&TILEMATRIXSET=PM&FORMAT=image/jpeg&TILEMATRIX={z}&TILEROW={y}&TILECOL={x}\"")
    }

    signingConfigs {
        if (hasProductionKey) {
            create("production") {
                storeFile = file(signingValue("storeFile", "LIVAREO_KEYSTORE_FILE")!!)
                storePassword = signingValue("storePassword", "LIVAREO_KEYSTORE_PASSWORD")
                keyAlias = signingValue("keyAlias", "LIVAREO_KEY_ALIAS")
                keyPassword = signingValue("keyPassword", "LIVAREO_KEY_PASSWORD")
            }
        }
    }

    // Un APK par architecture (plus léger à installer) + un APK universel. Le bundle AAB est découpé par Google Play.
    // AGP refuse APK multiples et bundle dans la même invocation (issuetracker 402800800) :
    // les splits sont désactivés quand une tâche « bundle » est demandée.
    val buildingBundle = gradle.startParameter.taskNames.any { it.contains("bundle", ignoreCase = true) }
    splits {
        abi {
            isEnable = !buildingBundle
            reset()
            include("arm64-v8a", "armeabi-v7a", "x86_64")
            isUniversalApk = true
        }
    }

    buildTypes {
        debug {
            applicationIdSuffix = ".debug"
            versionNameSuffix = "-debug"
        }
        release {
            isMinifyEnabled = true
            isShrinkResources = true
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")
            signingConfig = if (hasProductionKey) signingConfigs.getByName("production") else signingConfigs.getByName("debug")
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    buildFeatures {
        compose = true
        buildConfig = true
    }
    packaging {
        resources.excludes += setOf("/META-INF/{AL2.0,LGPL2.1}", "META-INF/LICENSE*", "META-INF/NOTICE*")
    }
    testOptions {
        unitTests.isIncludeAndroidResources = true
        unitTests.isReturnDefaultValues = true
        unitTests.all {
            // Robolectric télécharge android-all depuis le miroir Google de Maven Central (pas de redirection).
            it.systemProperty("robolectric.dependency.repo.url", "https://maven-central.storage-download.googleapis.com/maven2")
            it.maxHeapSize = "3g"
            // Captures d'écran de contrôle du design : ./gradlew testDebugUnitTest -Pscreenshots=true --tests "*ScreenshotTest*"
            it.systemProperty("livareo.screenshots", (project.findProperty("screenshots") ?: "false").toString())
        }
    }
    lint {
        abortOnError = true
        warningsAsErrors = false
        checkReleaseBuilds = true
        disable += setOf("GradleDependency", "NewerVersionAvailable", "AndroidGradlePluginVersion", "OldTargetApi")
        xmlReport = true
        htmlReport = true
    }
}

kotlin {
    compilerOptions {
        jvmTarget.set(org.jetbrains.kotlin.gradle.dsl.JvmTarget.JVM_17)
        freeCompilerArgs.addAll(
            "-opt-in=androidx.compose.material3.ExperimentalMaterial3Api",
            "-opt-in=androidx.compose.foundation.layout.ExperimentalLayoutApi",
        )
    }
}

ksp {
    arg("room.schemaLocation", "$projectDir/schemas")
    arg("room.generateKotlin", "true")
}

dependencies {
    implementation(libs.androidx.core.ktx)
    implementation(libs.androidx.core.splashscreen)
    implementation(libs.androidx.activity.compose)
    implementation(libs.androidx.lifecycle.runtime.compose)
    implementation(libs.androidx.lifecycle.viewmodel.compose)
    implementation(libs.androidx.lifecycle.process)
    implementation(libs.androidx.navigation.compose)

    implementation(platform(libs.compose.bom))
    implementation(libs.compose.ui)
    implementation(libs.compose.ui.graphics)
    implementation(libs.compose.ui.tooling.preview)
    implementation(libs.compose.material3)
    implementation(libs.compose.material.icons)
    debugImplementation(libs.compose.ui.tooling)
    debugImplementation(libs.compose.ui.test.manifest)

    implementation(libs.hilt.android)
    ksp(libs.hilt.compiler)
    implementation(libs.androidx.hilt.navigation.compose)
    implementation(libs.androidx.hilt.work)
    ksp(libs.androidx.hilt.compiler)

    implementation(libs.room.runtime)
    implementation(libs.room.ktx)
    ksp(libs.room.compiler)
    implementation(libs.datastore.preferences)
    implementation(libs.work.runtime)

    implementation(libs.camera.core)
    implementation(libs.camera.camera2)
    implementation(libs.camera.lifecycle)
    implementation(libs.camera.view)
    implementation(libs.mlkit.text)
    implementation(libs.mlkit.barcode)
    // Reconnaissance IA d'adresses dans le texte scanné (modèle français téléchargé une fois, analyse sur l'appareil).
    implementation(libs.mlkit.entity)
    implementation(libs.play.location)
    implementation(libs.maplibre)

    implementation(libs.retrofit)
    implementation(libs.retrofit.serialization)
    implementation(libs.okhttp)
    implementation(libs.kotlinx.serialization.json)
    implementation(libs.kotlinx.coroutines.android)
    implementation(libs.coil.compose)
    implementation(libs.exifinterface)

    testImplementation(libs.junit)
    testImplementation(libs.truth)
    testImplementation(libs.kotlinx.coroutines.test)
    testImplementation(libs.robolectric)
    testImplementation(libs.androidx.test.core)
    testImplementation(libs.androidx.test.junit)
    testImplementation(libs.room.testing)
    testImplementation(libs.okhttp.mockwebserver)
    testImplementation(libs.work.testing)
    testImplementation(platform(libs.compose.bom))
    testImplementation(libs.compose.ui.test.junit4)

    androidTestImplementation(libs.androidx.test.junit)
    androidTestImplementation(libs.androidx.espresso)
    androidTestImplementation(platform(libs.compose.bom))
    androidTestImplementation(libs.compose.ui.test.junit4)
}
