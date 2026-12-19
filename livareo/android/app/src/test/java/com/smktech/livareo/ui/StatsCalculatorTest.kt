package com.smktech.livareo.ui

import com.google.common.truth.Truth.assertThat
import com.smktech.livareo.data.db.StopEntity
import com.smktech.livareo.data.db.TourEntity
import com.smktech.livareo.data.db.TourWithStops
import com.smktech.livareo.domain.model.StopStatus
import com.smktech.livareo.domain.model.TimeWindowKind
import com.smktech.livareo.ui.screens.StatPeriod
import com.smktech.livareo.ui.screens.StatsCalculator
import org.junit.Test
import java.time.LocalDate
import java.time.ZoneId

class StatsCalculatorTest {
    private val today = LocalDate.of(2026, 12, 18)

    private fun tour(date: LocalDate, delivered: Int, failed: Int, measured: Double, planned: Int?, initial: Int?): TourWithStops {
        val t = TourEntity(name = "T", dateEpochDay = date.toEpochDay(), measuredDistanceM = measured, plannedDistanceM = planned, initialDistanceM = initial)
        val dayStart = date.atStartOfDay(ZoneId.systemDefault()).toInstant().toEpochMilli()
        val stops = List(delivered) { i ->
            StopEntity(tourId = t.id, addressLine = "a$i", status = StopStatus.DELIVERED, windowKind = TimeWindowKind.BEFORE, windowEndMin = 12 * 60,
                completedAt = dayStart + (if (i == 0) 13 else 10) * 3_600_000L)
        } + List(failed) { StopEntity(tourId = t.id, addressLine = "f$it", status = StopStatus.ABSENT) }
        return TourWithStops(t, stops)
    }

    @Test fun dailyBucketsSeparateRealAndEstimated() {
        val b = StatsCalculator.compute(StatPeriod.DAY, listOf(tour(today, 3, 1, 42_000.0, 50_000, 65_000), tour(today.minusDays(10), 9, 0, 1.0, 1, 2)), today)
        assertThat(b).hasSize(7)
        val last = b.last()
        assertThat(last.delivered).isEqualTo(3)
        assertThat(last.failed).isEqualTo(1)
        assertThat(last.measuredKm).isWithin(1e-6).of(42.0)
        assertThat(last.plannedKm).isWithin(1e-6).of(50.0)
        assertThat(last.savedKm).isWithin(1e-6).of(15.0)
        assertThat(last.withDeadline).isEqualTo(3)
        assertThat(last.onTime).isEqualTo(2)
        // La tournée d'il y a 10 jours est hors période.
        assertThat(b.sumOf { it.delivered }).isEqualTo(3)
    }

    @Test fun monthlyAndWeeklyRanges() {
        assertThat(StatsCalculator.range(StatPeriod.MONTH, today).first()).isEqualTo(LocalDate.of(2026, 7, 1))
        assertThat(StatsCalculator.range(StatPeriod.WEEK, today).last()).isEqualTo(LocalDate.of(2026, 12, 14))
        val b = StatsCalculator.compute(StatPeriod.MONTH, listOf(tour(LocalDate.of(2026, 11, 3), 4, 0, 0.0, null, null)), today)
        assertThat(b[4].delivered).isEqualTo(4)
        assertThat(b[4].savedKm).isEqualTo(0.0)
    }
}
