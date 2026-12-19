package com.smktech.livareo.data.sync

import android.content.Context
import android.security.keystore.KeyGenParameterSpec
import android.security.keystore.KeyProperties
import android.util.Base64
import androidx.hilt.work.HiltWorker
import androidx.work.BackoffPolicy
import androidx.work.Constraints
import androidx.work.CoroutineWorker
import androidx.work.ExistingWorkPolicy
import androidx.work.NetworkType
import androidx.work.OneTimeWorkRequestBuilder
import androidx.work.WorkManager
import androidx.work.WorkerParameters
import com.smktech.livareo.data.db.LivareoDatabase
import com.smktech.livareo.data.repo.SettingsRepository
import dagger.assisted.Assisted
import dagger.assisted.AssistedInject
import dagger.hilt.android.qualifiers.ApplicationContext
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import kotlinx.serialization.Serializable
import kotlinx.serialization.json.Json
import kotlinx.serialization.json.JsonElement
import kotlinx.serialization.json.jsonArray
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.jsonPrimitive
import okhttp3.MediaType.Companion.toMediaType
import okhttp3.OkHttpClient
import okhttp3.Request
import okhttp3.RequestBody.Companion.toRequestBody
import java.io.IOException
import java.security.KeyStore
import java.util.concurrent.TimeUnit
import javax.crypto.Cipher
import javax.crypto.KeyGenerator
import javax.crypto.SecretKey
import javax.crypto.spec.GCMParameterSpec
import javax.inject.Inject
import javax.inject.Singleton

/**
 * Stockage chiffré du jeton de session : clé AES-256-GCM non exportable dans l'Android Keystore.
 * Aucun secret serveur n'est embarqué dans l'APK.
 */
@Singleton
class SecureTokenStore @Inject constructor(@ApplicationContext private val context: Context) {
    private val prefs = context.getSharedPreferences("livareo_secure", Context.MODE_PRIVATE)
    private val alias = "livareo_token_key"

    private fun key(): SecretKey {
        val ks = KeyStore.getInstance("AndroidKeyStore").apply { load(null) }
        (ks.getEntry(alias, null) as? KeyStore.SecretKeyEntry)?.let { return it.secretKey }
        val gen = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, "AndroidKeyStore")
        gen.init(
            KeyGenParameterSpec.Builder(alias, KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT)
                .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
                .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
                .setKeySize(256)
                .build(),
        )
        return gen.generateKey()
    }

    fun save(token: String) {
        val cipher = Cipher.getInstance("AES/GCM/NoPadding").apply { init(Cipher.ENCRYPT_MODE, key()) }
        val enc = cipher.doFinal(token.toByteArray())
        prefs.edit()
            .putString("iv", Base64.encodeToString(cipher.iv, Base64.NO_WRAP))
            .putString("token", Base64.encodeToString(enc, Base64.NO_WRAP))
            .apply()
    }

    fun read(): String? = runCatching {
        val iv = Base64.decode(prefs.getString("iv", null) ?: return null, Base64.NO_WRAP)
        val data = Base64.decode(prefs.getString("token", null) ?: return null, Base64.NO_WRAP)
        val cipher = Cipher.getInstance("AES/GCM/NoPadding").apply { init(Cipher.DECRYPT_MODE, key(), GCMParameterSpec(128, iv)) }
        String(cipher.doFinal(data))
    }.getOrNull()

    fun clear() { prefs.edit().clear().apply() }
}

@Serializable
data class SyncOperation(val opId: String, val entityType: String, val entityId: String, val op: String, val payload: JsonElement, val createdAt: Long)

@Serializable
data class SyncRequest(val deviceId: String, val operations: List<SyncOperation>)

/** Client de l'API Livaréo (backend FastAPI de SMKTECH, documenté en OpenAPI sur /docs). */
class BackendClient(private val client: OkHttpClient, private val json: Json) {
    private val mediaJson = "application/json".toMediaType()

    suspend fun login(baseUrl: String, email: String, password: String): String = withContext(Dispatchers.IO) {
        val body = """{"email":${json.encodeToString(email)},"password":${json.encodeToString(password)}}"""
        val req = Request.Builder().url(baseUrl.trimEnd('/') + "/v1/auth/login").post(body.toRequestBody(mediaJson)).build()
        client.newCall(req).execute().use { r ->
            if (r.code == 401) throw IOException("Identifiants incorrects")
            if (!r.isSuccessful) throw IOException("Serveur : HTTP ${r.code}")
            json.parseToJsonElement(r.body!!.string()).jsonObject["access_token"]!!.jsonPrimitive.content
        }
    }

    /** Envoie un lot d'opérations ; renvoie les opId acceptés (déjà reçus compris : idempotent). */
    suspend fun push(baseUrl: String, token: String, request: SyncRequest): Set<String> = withContext(Dispatchers.IO) {
        val req = Request.Builder().url(baseUrl.trimEnd('/') + "/v1/sync")
            .header("Authorization", "Bearer $token")
            .post(json.encodeToString(request).toRequestBody(mediaJson)).build()
        client.newCall(req).execute().use { r ->
            if (r.code == 401) throw SecurityException("Session expirée")
            if (!r.isSuccessful) throw IOException("Serveur : HTTP ${r.code}")
            val root = json.parseToJsonElement(r.body!!.string()).jsonObject
            root["accepted"]?.jsonArray?.map { it.jsonPrimitive.content }?.toSet() ?: emptySet()
        }
    }
}

/**
 * Synchronisation différée : vide la file d'attente persistante quand le réseau revient.
 * Sans compte (mode local autonome), les opérations restent sur l'appareil et rien n'est envoyé.
 */
@HiltWorker
class SyncWorker @AssistedInject constructor(
    @Assisted context: Context,
    @Assisted params: WorkerParameters,
    private val db: LivareoDatabase,
    private val settings: SettingsRepository,
    private val tokens: SecureTokenStore,
    private val backend: BackendClient,
    private val json: Json,
) : CoroutineWorker(context, params) {
    override suspend fun doWork(): Result {
        val s = settings.current()
        val token = tokens.read()
        if (s.backendUrl.isBlank() || token == null) return Result.success()
        val deviceId = applicationContext.getSharedPreferences("livareo_device", Context.MODE_PRIVATE).let { p ->
            p.getString("id", null) ?: java.util.UUID.randomUUID().toString().also { p.edit().putString("id", it).apply() }
        }
        while (true) {
            val batch = db.sync().next(100)
            if (batch.isEmpty()) return Result.success()
            val ops = batch.map { SyncOperation(it.opId, it.entityType, it.entityId, it.op, json.parseToJsonElement(it.payload), it.createdAt) }
            try {
                val accepted = backend.push(s.backendUrl, token, SyncRequest(deviceId, ops))
                val done = batch.filter { it.opId in accepted }.map { it.id }
                if (done.isNotEmpty()) db.sync().remove(done)
                if (done.size < batch.size) {
                    db.sync().markFailed(batch.filter { it.opId !in accepted }.map { it.id }, "Refusé par le serveur")
                    return Result.retry()
                }
            } catch (e: SecurityException) {
                tokens.clear()
                return Result.failure()
            } catch (e: IOException) {
                db.sync().markFailed(batch.map { it.id }, e.message ?: "Erreur réseau")
                return Result.retry()
            }
        }
    }

    companion object {
        fun enqueue(context: Context) {
            val req = OneTimeWorkRequestBuilder<SyncWorker>()
                .setConstraints(Constraints.Builder().setRequiredNetworkType(NetworkType.CONNECTED).build())
                .setBackoffCriteria(BackoffPolicy.EXPONENTIAL, 30, TimeUnit.SECONDS)
                .build()
            WorkManager.getInstance(context).enqueueUniqueWork("livareo-sync", ExistingWorkPolicy.APPEND_OR_REPLACE, req)
        }
    }
}
