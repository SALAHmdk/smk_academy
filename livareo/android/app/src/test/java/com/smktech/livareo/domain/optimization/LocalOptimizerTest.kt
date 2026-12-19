package com.smktech.livareo.domain.optimization

import com.google.common.truth.Truth.assertThat
import com.smktech.livareo.domain.model.LatLng
import com.smktech.livareo.domain.model.OptimizationMode
import com.smktech.livareo.domain.model.Priority
import com.smktech.livareo.domain.model.SequenceConstraint
import kotlinx.coroutines.runBlocking
import org.junit.Test
import kotlin.random.Random

class LocalOptimizerTest {
    private val depot = LatLng(48.8566, 2.3522)

    /** Points fictifs reproductibles autour de Paris (±8 km). */
    private fun points(n: Int, seed: Int = 42): List<LatLng> {
        val r = Random(seed)
        return List(n) { LatLng(depot.lat + (r.nextDouble() - 0.5) * 0.15, depot.lng + (r.nextDouble() - 0.5) * 0.22) }
    }

    private fun problem(
        pts: List<LatLng>,
        mode: OptimizationMode = OptimizationMode.SHORTEST,
        returnToDepot: Boolean = true,
        customize: (Int, OptStop) -> OptStop = { _, s -> s },
        capacity: Int? = null,
        breaks: List<BreakSpec> = emptyList(),
        timeLimitMs: Long = 2_500,
    ): OptProblem {
        val all = listOf(depot) + pts + if (returnToDepot) listOf(depot) else emptyList()
        val m = TravelMatrix.haversine(all)
        val stops = pts.indices.map { i -> customize(i, OptStop("s$i", i + 1, serviceSec = 120, demand = 1)) }
        return OptProblem(m, 0, if (returnToDepot) all.lastIndex else null, stops, mode, capacity, breaks, timeLimitMs)
    }

    private fun run(p: OptProblem) = runBlocking { LocalOptimizer().optimize(p) }

    private fun assertComplete(p: OptProblem, r: OptResult) {
        val ids = r.orderedIds + r.unassigned.map { it.stopId }
        // Aucun arrêt perdu ni dupliqué : chaque arrêt est soit planifié, soit listé avec sa raison.
        assertThat(ids).containsExactlyElementsIn(p.stops.map { it.id })
        assertThat(r.orderedIds.toSet().size).isEqualTo(r.orderedIds.size)
    }

    private fun scale(n: Int) {
        val p = problem(points(n), timeLimitMs = if (n > 100) 4_000 else 2_500)
        val started = System.currentTimeMillis()
        val r = run(p)
        val elapsed = System.currentTimeMillis() - started
        assertComplete(p, r)
        assertThat(r.unassigned).isEmpty()
        assertThat(r.approximate).isTrue()
        // L'ordre optimisé ne doit jamais être plus long que l'ordre de saisie.
        assertThat(r.schedule.totalDistance).isAtMost(r.initialSchedule!!.totalDistance)
        // Limite de temps respectée (marge pour la construction initiale et la JVM de test).
        assertThat(elapsed).isLessThan(p.timeLimitMs + 6_000)
        println("n=$n : ${r.schedule.totalDistance / 1000} km au lieu de ${r.initialSchedule!!.totalDistance / 1000} km, ${elapsed} ms")
    }

    @Test fun optimizes10Stops() = scale(10)
    @Test fun optimizes50Stops() = scale(50)
    @Test fun optimizes100Stops() = scale(100)
    @Test fun optimizes200Stops() = scale(200)
    @Test fun optimizes300Stops() = scale(300)

    @Test fun savesDistanceOnShuffledInput() {
        // Points sur une ligne saisis dans le désordre : le gain doit être net.
        val line = (1..20).map { LatLng(depot.lat, depot.lng + it * 0.01) }.shuffled(Random(3))
        val r = run(problem(line, returnToDepot = false))
        assertThat(r.schedule.totalDistance).isLessThan((r.initialSchedule!!.totalDistance * 0.6).toInt())
    }

    @Test fun respectsHardTimeWindows() {
        val pts = points(15, seed = 7)
        // L'arrêt 9 doit être servi dans les 20 premières minutes, l'arrêt 2 pas avant 1 h 30.
        val p = problem(pts, mode = OptimizationMode.DEADLINES, customize = { i, s ->
            when (i) { 9 -> s.copy(windowEnd = 20 * 60); 2 -> s.copy(windowStart = 90 * 60); else -> s }
        })
        val r = run(p)
        assertComplete(p, r)
        val t = r.schedule.timings.associateBy { it.stopId }
        assertThat(t.getValue("s9").serviceStart).isAtMost(20 * 60)
        assertThat(t.getValue("s2").serviceStart).isAtLeast(90 * 60)
        assertThat(r.schedule.hardViolations).isEqualTo(0)
    }

    @Test fun impossibleWindowIsReportedNotDropped() {
        val far = listOf(LatLng(49.5, 3.5)) + points(5)
        // 80 km à parcourir en 5 minutes : impossible.
        val p = problem(far, customize = { i, s -> if (i == 0) s.copy(windowEnd = 5 * 60) else s })
        val r = run(p)
        assertComplete(p, r)
        val u = r.unassigned.single()
        assertThat(u.stopId).isEqualTo("s0")
        assertThat(u.reason).isEqualTo(UnassignedReason.WINDOW_UNREACHABLE)
        assertThat(u.reason.suggestion).isNotEmpty()
    }

    @Test fun conflictingWindowsKeepFeasibleStops() {
        val pts = listOf(LatLng(48.80, 2.25), LatLng(48.92, 2.45), LatLng(48.86, 2.35))
        // Deux rendez-vous à 15 km l'un de l'autre au même moment : un seul est tenable.
        val p = problem(pts, customize = { i, s ->
            when (i) { 0 -> s.copy(windowStart = 40 * 60, windowEnd = 45 * 60); 1 -> s.copy(windowStart = 40 * 60, windowEnd = 45 * 60); else -> s }
        })
        val r = run(p)
        assertComplete(p, r)
        assertThat(r.unassigned).hasSize(1)
        assertThat(r.unassigned.single().reason).isAnyOf(UnassignedReason.WINDOW_CONFLICT, UnassignedReason.WINDOW_UNREACHABLE)
        assertThat(r.schedule.hardViolations).isEqualTo(0)
    }

    @Test fun softWindowNeverDropsStop() {
        val far = listOf(LatLng(49.5, 3.5)) + points(4)
        val p = problem(far, customize = { i, s -> if (i == 0) s.copy(windowEnd = 5 * 60, hardWindow = false) else s })
        val r = run(p)
        assertThat(r.unassigned).isEmpty()
        assertThat(r.schedule.softLatenessSec).isGreaterThan(0)
    }

    @Test fun firstAndLastConstraints() {
        val p = problem(points(12, seed = 11), customize = { i, s ->
            when (i) { 5 -> s.copy(sequence = SequenceConstraint.FIRST); 3 -> s.copy(sequence = SequenceConstraint.LAST); else -> s }
        })
        val r = run(p)
        assertThat(r.orderedIds.first()).isEqualTo("s5")
        assertThat(r.orderedIds.last()).isEqualTo("s3")
    }

    @Test fun lockedStopsKeepTheirRank() {
        val p = problem(points(12, seed = 5), customize = { i, s -> if (i == 4 || i == 8) s.copy(locked = true) else s })
        val r = run(p)
        assertThat(r.orderedIds[4]).isEqualTo("s4")
        assertThat(r.orderedIds[8]).isEqualTo("s8")
    }

    @Test fun manualModeKeepsOrderAndComputesTimes() {
        val p = problem(points(8), mode = OptimizationMode.MANUAL)
        val r = run(p)
        assertThat(r.orderedIds).containsExactlyElementsIn(p.stops.map { it.id }).inOrder()
        assertThat(r.schedule.timings).hasSize(8)
    }

    @Test fun capacityOverflowIsExplained() {
        val p = problem(points(6), capacity = 10, customize = { i, s -> s.copy(demand = if (i == 0) 15 else 2) })
        val r = run(p)
        assertComplete(p, r)
        assertThat(r.unassigned.map { it.reason }).containsExactly(UnassignedReason.CAPACITY)
        assertThat(r.schedule.capacityViolation).isFalse()
    }

    @Test fun breakIsScheduled() {
        val p = problem(points(20), breaks = listOf(BreakSpec(30 * 60, 60 * 60, 30 * 60)))
        val r = run(p)
        assertThat(r.schedule.breakSec).isEqualTo(30 * 60)
        assertThat(r.schedule.endSec).isAtLeast(r.schedule.drivingSec + r.schedule.serviceSec + 30 * 60)
    }

    @Test fun unreachablePointIsReported() {
        val pts = points(4)
        val all = listOf(depot) + pts + listOf(depot)
        val base = TravelMatrix.haversine(all)
        val dur = base.durations.copyOf(); val dist = base.distances.copyOf()
        val n = all.size
        // Le point 2 (arrêt s1) n'est relié à rien : île sans pont, erreur de géocodage…
        for (k in 0 until n) if (k != 2) { dur[2 * n + k] = 9_999_999; dur[k * n + 2] = 9_999_999 }
        val m = TravelMatrix(n, dur, dist, approximate = false, provider = "test")
        val p = OptProblem(m, 0, n - 1, pts.indices.map { OptStop("s$it", it + 1, 60) }, OptimizationMode.FASTEST)
        val r = run(p)
        assertThat(r.unassigned.single().stopId).isEqualTo("s1")
        assertThat(r.unassigned.single().reason).isEqualTo(UnassignedReason.NO_ROUTE)
        assertThat(r.approximate).isFalse()
    }

    @Test fun urgentStopsComeEarlyInDeadlineMode() {
        val p = problem(points(25, seed = 9), mode = OptimizationMode.DEADLINES, customize = { i, s -> if (i == 20) s.copy(priority = Priority.URGENT) else s })
        val r = run(p)
        assertThat(r.orderedIds.indexOf("s20")).isLessThan(12)
    }

    @Test fun reoptimizationFromCurrentPositionWithRemainingStops() {
        // Simulation d'une tournée en cours : 10 arrêts restants depuis une position réelle.
        val remaining = points(10, seed = 21)
        val current = LatLng(48.87, 2.30)
        val all = listOf(current) + remaining + listOf(depot)
        val p = OptProblem(TravelMatrix.haversine(all), 0, all.lastIndex, remaining.indices.map { OptStop("r$it", it + 1, 120) }, OptimizationMode.BALANCED)
        val r = run(p)
        assertThat(r.orderedIds).hasSize(10)
        assertThat(r.schedule.timings.first().legDistance).isGreaterThan(0)
    }

    @Test fun haversineMatrixIsSymmetricAndApproximate() {
        val m = TravelMatrix.haversine(points(5))
        assertThat(m.approximate).isTrue()
        assertThat(m.distance(1, 3)).isEqualTo(m.distance(3, 1))
        assertThat(m.duration(2, 2)).isEqualTo(0)
        // Paris – Lyon ≈ 392 km à vol d'oiseau.
        assertThat(haversineMeters(LatLng(48.8566, 2.3522), LatLng(45.7640, 4.8357))).isWithin(5_000.0).of(392_000.0)
    }
}
