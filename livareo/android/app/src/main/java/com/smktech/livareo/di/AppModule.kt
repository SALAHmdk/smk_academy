package com.smktech.livareo.di

import android.content.Context
import androidx.room.Room
import com.smktech.livareo.BuildConfig
import com.smktech.livareo.data.db.LivareoDatabase
import com.smktech.livareo.data.remote.GeocodingService
import com.smktech.livareo.data.remote.IgnGeocoder
import com.smktech.livareo.data.remote.PhotonGeocoder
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
    fun geocoding(http: OkHttpClient, db: LivareoDatabase, json: Json): GeocodingService =
        GeocodingService(IgnGeocoder(http, BuildConfig.IGN_GEOCODING_URL, json), PhotonGeocoder(http, json), db.cache(), json)

    @Provides @Singleton
    fun backend(http: OkHttpClient, json: Json): BackendClient = BackendClient(http, json)
}
