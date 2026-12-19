package com.smktech.livareo.data.db

import androidx.room.Dao
import androidx.room.Database
import androidx.room.Embedded
import androidx.room.Insert
import androidx.room.OnConflictStrategy
import androidx.room.Query
import androidx.room.Relation
import androidx.room.RoomDatabase
import androidx.room.Transaction
import androidx.room.Update
import androidx.room.Upsert
import com.smktech.livareo.domain.model.StopStatus
import kotlinx.coroutines.flow.Flow

data class TourWithStops(
    @Embedded val tour: TourEntity,
    @Relation(parentColumn = "id", entityColumn = "tourId")
    val stops: List<StopEntity>,
) {
    val ordered: List<StopEntity> get() = stops.sortedWith(compareBy({ it.sequence }, { it.entryIndex }))
    val total: Int get() = stops.count { it.status != StopStatus.CANCELLED }
    val done: Int get() = stops.count { it.status == StopStatus.DELIVERED }
    val failed: Int get() = stops.count { it.status.isFailure }
    val remaining: Int get() = stops.count { !it.status.isFinal }
    val progress: Float get() = if (total == 0) 0f else stops.count { it.status.isFinal && it.status != StopStatus.CANCELLED } / total.toFloat()
}

/** Ligne agrégée pour les statistiques. */
data class DayStats(
    val dateEpochDay: Long,
    val total: Int,
    val delivered: Int,
    val failed: Int,
    val onTime: Int,
    val withDeadline: Int,
    val measuredKm: Double,
    val plannedKm: Double,
    val savedKm: Double,
    val serviceSec: Long,
)

@Dao
interface TourDao {
    @Transaction
    @Query("SELECT * FROM tours WHERE isTemplate = 0 AND archived = 0 ORDER BY dateEpochDay DESC, startTimeMin DESC")
    fun observeActiveTours(): Flow<List<TourWithStops>>

    @Transaction
    @Query("SELECT * FROM tours WHERE isTemplate = 0 AND archived = 1 ORDER BY dateEpochDay DESC")
    fun observeArchived(): Flow<List<TourWithStops>>

    @Transaction
    @Query("SELECT * FROM tours WHERE isTemplate = 1 ORDER BY name")
    fun observeTemplates(): Flow<List<TourWithStops>>

    @Transaction
    @Query("SELECT * FROM tours WHERE id = :id")
    fun observeTour(id: String): Flow<TourWithStops?>

    @Transaction
    @Query("SELECT * FROM tours WHERE id = :id")
    suspend fun getTour(id: String): TourWithStops?

    @Query("SELECT * FROM tours WHERE id = :id")
    suspend fun getTourEntity(id: String): TourEntity?

    @Transaction
    @Query("SELECT * FROM tours WHERE isTemplate = 0 AND (status = 'IN_PROGRESS' OR status = 'PAUSED') ORDER BY startedAt DESC LIMIT 1")
    fun observeCurrentTour(): Flow<TourWithStops?>

    @Transaction
    @Query("SELECT * FROM tours WHERE isTemplate = 0 AND dateEpochDay = :day AND archived = 0 ORDER BY startTimeMin")
    fun observeToursOfDay(day: Long): Flow<List<TourWithStops>>

    @Transaction
    @Query("SELECT * FROM tours WHERE isTemplate = 0 AND dateEpochDay BETWEEN :from AND :to")
    suspend fun toursBetween(from: Long, to: Long): List<TourWithStops>

    @Transaction
    @Query("SELECT * FROM tours")
    suspend fun allTours(): List<TourWithStops>

    @Upsert
    suspend fun upsert(tour: TourEntity)

    @Query("DELETE FROM tours WHERE id = :id")
    suspend fun delete(id: String)

    @Query("DELETE FROM tours WHERE isTemplate = 0 AND completedAt IS NOT NULL AND completedAt < :before")
    suspend fun deleteCompletedBefore(before: Long): Int
}

@Dao
interface StopDao {
    @Query("SELECT * FROM stops WHERE tourId = :tourId ORDER BY sequence, entryIndex")
    fun observeStops(tourId: String): Flow<List<StopEntity>>

    @Query("SELECT * FROM stops WHERE tourId = :tourId ORDER BY sequence, entryIndex")
    suspend fun stopsOf(tourId: String): List<StopEntity>

    @Query("SELECT * FROM stops WHERE id = :id")
    fun observeStop(id: String): Flow<StopEntity?>

    @Query("SELECT * FROM stops WHERE id = :id")
    suspend fun get(id: String): StopEntity?

    @Upsert
    suspend fun upsert(stop: StopEntity)

    @Upsert
    suspend fun upsertAll(stops: List<StopEntity>)

    @Update
    suspend fun updateAll(stops: List<StopEntity>)

    @Query("DELETE FROM stops WHERE id = :id")
    suspend fun delete(id: String)

    @Query("SELECT COALESCE(MAX(entryIndex), -1) FROM stops WHERE tourId = :tourId")
    suspend fun maxEntryIndex(tourId: String): Int

    @Query("SELECT COALESCE(MAX(sequence), -1) FROM stops WHERE tourId = :tourId")
    suspend fun maxSequence(tourId: String): Int

    @Query("SELECT * FROM stops WHERE geocodeQuality = 'PENDING'")
    suspend fun pendingGeocode(): List<StopEntity>
}

@Dao
interface ParcelDao {
    @Query("SELECT * FROM parcels WHERE tourId = :tourId")
    fun observeForTour(tourId: String): Flow<List<ParcelEntity>>

    @Query("SELECT * FROM parcels WHERE stopId = :stopId")
    fun observeForStop(stopId: String): Flow<List<ParcelEntity>>

    @Query("SELECT * FROM parcels WHERE tourId = :tourId AND barcode = :barcode LIMIT 1")
    suspend fun find(tourId: String, barcode: String): ParcelEntity?

    @Query("SELECT * FROM parcels WHERE barcode = :barcode ORDER BY createdAt DESC LIMIT 1")
    suspend fun findAny(barcode: String): ParcelEntity?

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun upsert(parcel: ParcelEntity)

    @Query("DELETE FROM parcels WHERE id = :id")
    suspend fun delete(id: String)
}

@Dao
interface EventDao {
    @Insert
    suspend fun insert(event: StopEventEntity)

    @Query("SELECT * FROM stop_events WHERE stopId = :stopId ORDER BY timestamp DESC")
    fun observeForStop(stopId: String): Flow<List<StopEventEntity>>

    @Query("SELECT * FROM stop_events ORDER BY timestamp DESC LIMIT :limit")
    fun observeRecent(limit: Int): Flow<List<StopEventEntity>>
}

@Dao
interface ProofDao {
    @Upsert
    suspend fun upsert(proof: ProofEntity)

    @Query("SELECT * FROM proofs WHERE stopId = :stopId ORDER BY timestamp DESC")
    fun observeForStop(stopId: String): Flow<List<ProofEntity>>

    @Query("SELECT * FROM proofs")
    suspend fun all(): List<ProofEntity>

    @Query("SELECT * FROM proofs WHERE timestamp < :before")
    suspend fun olderThan(before: Long): List<ProofEntity>

    @Query("DELETE FROM proofs WHERE id = :id")
    suspend fun delete(id: String)
}

@Dao
interface PlaceDao {
    @Query("SELECT * FROM places ORDER BY label")
    fun observeAll(): Flow<List<PlaceEntity>>

    @Upsert
    suspend fun upsert(place: PlaceEntity)

    @Query("DELETE FROM places WHERE id = :id")
    suspend fun delete(id: String)
}

@Dao
interface CacheDao {
    @Query("SELECT * FROM matrix_cache WHERE `key` = :key")
    suspend fun matrix(key: String): MatrixCacheEntity?

    @Query("SELECT * FROM matrix_cache WHERE tourId = :tourId ORDER BY createdAt DESC LIMIT 1")
    suspend fun latestMatrixForTour(tourId: String): MatrixCacheEntity?

    @Upsert
    suspend fun putMatrix(entry: MatrixCacheEntity)

    @Query("SELECT * FROM geocode_cache WHERE `query` = :q AND createdAt > :minDate")
    suspend fun geocode(q: String, minDate: Long): GeocodeCacheEntity?

    @Upsert
    suspend fun putGeocode(entry: GeocodeCacheEntity)

    @Query("DELETE FROM geocode_cache WHERE createdAt < :before")
    suspend fun purgeGeocode(before: Long)

    @Query("DELETE FROM matrix_cache WHERE createdAt < :before")
    suspend fun purgeMatrix(before: Long)
}

@Dao
interface SyncDao {
    @Insert
    suspend fun enqueue(op: SyncOpEntity)

    @Query("SELECT * FROM sync_queue ORDER BY id LIMIT :limit")
    suspend fun next(limit: Int): List<SyncOpEntity>

    @Query("DELETE FROM sync_queue WHERE id IN (:ids)")
    suspend fun remove(ids: List<Long>)

    @Query("UPDATE sync_queue SET attempts = attempts + 1, lastError = :error WHERE id IN (:ids)")
    suspend fun markFailed(ids: List<Long>, error: String)

    @Query("SELECT COUNT(*) FROM sync_queue")
    fun observeCount(): Flow<Int>
}

@Database(
    entities = [
        TourEntity::class, StopEntity::class, ParcelEntity::class, StopEventEntity::class, ProofEntity::class,
        PlaceEntity::class, MatrixCacheEntity::class, GeocodeCacheEntity::class, SyncOpEntity::class,
    ],
    version = 1,
    exportSchema = true,
)
abstract class LivareoDatabase : RoomDatabase() {
    abstract fun tours(): TourDao
    abstract fun stops(): StopDao
    abstract fun parcels(): ParcelDao
    abstract fun events(): EventDao
    abstract fun proofs(): ProofDao
    abstract fun places(): PlaceDao
    abstract fun cache(): CacheDao
    abstract fun sync(): SyncDao
}
