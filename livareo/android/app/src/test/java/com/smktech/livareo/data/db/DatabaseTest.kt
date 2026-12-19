package com.smktech.livareo.data.db

import android.app.Application
import androidx.room.Room
import androidx.test.core.app.ApplicationProvider
import com.google.common.truth.Truth.assertThat
import com.smktech.livareo.domain.model.StopStatus
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.runBlocking
import org.junit.After
import org.junit.Before
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config

@RunWith(RobolectricTestRunner::class)
@Config(sdk = [35], application = Application::class)
class DatabaseTest {
    private lateinit var db: LivareoDatabase

    @Before fun open() {
        db = Room.inMemoryDatabaseBuilder(ApplicationProvider.getApplicationContext(), LivareoDatabase::class.java).allowMainThreadQueries().build()
    }

    @After fun close() = db.close()

    @Test fun tourWithOrderedStopsAndCascade() = runBlocking {
        val tour = TourEntity(name = "Tournée test (fictive)")
        db.tours().upsert(tour)
        // Deux colis à la même adresse restent deux livraisons distinctes.
        db.stops().upsertAll(listOf(
            StopEntity(tourId = tour.id, sequence = 2, addressLine = "2 rue B"),
            StopEntity(tourId = tour.id, sequence = 0, addressLine = "1 rue A", parcelRef = "P1"),
            StopEntity(tourId = tour.id, sequence = 1, addressLine = "1 rue A", parcelRef = "P2", status = StopStatus.DELIVERED),
        ))
        val tw = db.tours().observeTour(tour.id).first()!!
        assertThat(tw.ordered.map { it.sequence }).containsExactly(0, 1, 2).inOrder()
        assertThat(tw.total).isEqualTo(3)
        assertThat(tw.remaining).isEqualTo(2)
        assertThat(tw.progress).isWithin(0.01f).of(1 / 3f)
        db.tours().delete(tour.id)
        assertThat(db.tours().observeTour(tour.id).first()).isNull()
        assertThat(db.stops().get(tw.stops.first().id)).isNull()
    }

    @Test fun parcelsLookupByBarcode() = runBlocking {
        val tour = TourEntity(name = "T"); db.tours().upsert(tour)
        val stop = StopEntity(tourId = tour.id, addressLine = "3 rue C"); db.stops().upsert(stop)
        db.parcels().upsert(ParcelEntity(stopId = stop.id, tourId = tour.id, barcode = "ABC123"))
        assertThat(db.parcels().find(tour.id, "ABC123")?.stopId).isEqualTo(stop.id)
        assertThat(db.parcels().find(tour.id, "NOPE")).isNull()
    }
}
