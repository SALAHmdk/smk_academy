package com.smktech.livareo.di

import android.content.Context
import androidx.room.Room
import com.smktech.livareo.BuildConfig
import com.smktech.livareo.data.db.LivareoDatabase
import com.smktech.livareo.data.remote.GeocodingService
import com.smktech.livareo.data.remote.GooglePlacesClient
import com.smktech.livareo.data.remote.GooglePlacesGeocoder
import com.smktech.livareo.data.remote.IgnGeocoder
import com.smktech.livareo.data.remote.PlacesKeyStore
import com.smktech.livareo.data.remote.signingCertSha1
import com.smktech.livareo.data.remote.PhotonGeocoder
import com.smktech.livareo.data.remote.SystemGeocoder
import com.smktech.livareo.data.remote.asGeocodeCache
import com.smktech.livareo.data.remote.defaultHttpClient
import com.smktech.livareo.data.sync.BackendClient
import dagger.Module
import dagger.Provides
import dagger.hilt.InstallIn
import dagger.hilt.android.qualifiers.ApplicationContext
import dagger.hilt.components.SingletonComponent
import kotlinx.serialization.json.Json
import okhttp3.OkHttpClient
import javax.inject.Singleton

@Module
@InstallIn(SingletonComponent::class)
object AppModule {
    @Provides @Singleton
    fun json(): Json = Json { ignoreUnknownKeys = true; encodeDefaults = true; explicitNulls = false }

    @Provides @Singleton
    fun http(): OkHttpClient = defaultHttpClient()

    @Provides @Singleton
    fun database(@ApplicationContext context: Context): LivareoDatabase =
        Room.databaseBuilder(context, LivareoDatabase::class.java, "livareo.db").build()

    @Provides @Singleton
    fun googlePlaces(@ApplicationContext context: Context, http: OkHttpClient, json: Json, keys: PlacesKeyStore): GooglePlacesClient =
        GooglePlacesClient(http, json, apiKey = { keys.key.value }, androidPackage = context.packageName, androidCertSha1 = signingCertSha1(context))

    @Provides @Singleton
    fun geocoding(@ApplicationContext context: Context, http: OkHttpClient, db: LivareoDatabase, json: Json, places: GooglePlacesClient): GeocodingService =
        GeocodingService(
            providers = listOf(
                IgnGeocoder(http, BuildConfig.IGN_GEOCODING_URL, json),
                // Mêmes données que Google Maps (entreprises, enseignes) si une clé est configurée.
                GooglePlacesGeocoder(places),
                SystemGeocoder(context),
                PhotonGeocoder(http, json),
                IgnGeocoder(http, BuildConfig.IGN_GEOCODING_URL, json, index = "poi"),
            ),
            cache = db.cache().asGeocodeCache(),
            json = json,
        )

    @Provides @Singleton
    fun backend(http: OkHttpClient, json: Json): BackendClient = BackendClient(http, json)
}
