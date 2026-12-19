package com.smktech.livareo.domain.optimization

import com.smktech.livareo.domain.model.OptimizationMode
import com.smktech.livareo.domain.model.Priority

/**
 * Simule une tournée dans un ordre donné : temps de trajet, attentes, service, pause,
 * charge du véhicule, retards. C'est la source unique des horaires affichés (ETA) quel que soit
 * le moteur ayant produit l'ordre.
 */
class ScheduleEvaluator(private val problem: OptProblem) {
    private val stops = problem.stops
    private val matrix = problem.matrix
    private val indexById = stops.withIndex().associate { it.value.id to it.index }

    fun simulate(order: IntArray, collectTimings: Boolean = true): Schedule {
        var t = 0
        var pos = problem.startIndex
        var dist = 0
        var driving = 0
        var service = 0
        var waiting = 0
        var breakSec = 0
        var breakStart: Int? = null
        var hardViolations = 0
        var hardLate = 0
        var softLate = 0
        var precedence = 0
        val pendingBreaks = ArrayDeque(problem.breaks.sortedBy { it.earliestStart })
        var load = 0
        for (i in order) if (!stops[i].isPickup) load += stops[i].demand
        var capacityViolation = problem.capacity != null && load > problem.capacity
        val visited = if (stops.any { it.mustFollow != null }) HashSet<String>() else null
        val timings = if (collectTimings) ArrayList<StopTiming>(order.size) else null

        fun maybeBreak(nextLeg: Int) {
            val b = pendingBreaks.firstOrNull() ?: return
            if (t >= b.earliestStart || t + nextLeg > b.latestStart) {
                val start = maxOf(t, b.earliestStart)
                waiting += start - t
                breakStart = breakStart ?: start
                t = start + b.durationSec
                breakSec += b.durationSec
                pendingBreaks.removeFirst()
            }
        }

        for (i in order) {
            val s = stops[i]
            val leg = matrix.duration(pos, s.matrixIndex)
            maybeBreak(leg)
            val legDist = matrix.distance(pos, s.matrixIndex)
            t += leg
            driving += leg
            dist += legDist
            val arrival = t
            var wait = 0
            if (s.windowStart != null && t < s.windowStart) {
                wait = s.windowStart - t
                t = s.windowStart
            }
            waiting += wait
            var late = 0
            if (s.windowEnd != null && t > s.windowEnd) {
                late = t - s.windowEnd
                if (s.hardWindow) {
                    hardViolations++
                    hardLate += late
                } else {
                    softLate += late
                }
            }
            val serviceStart = t
            t += s.serviceSec
            service += s.serviceSec
            if (s.isPickup) load += s.demand else load -= s.demand
            if (problem.capacity != null && load > problem.capacity) capacityViolation = true
            if (visited != null) {
                if (s.mustFollow != null && s.mustFollow !in visited) precedence++
                visited.add(s.id)
            }
            timings?.add(StopTiming(s.id, arrival, serviceStart, t, wait, late, legDist, leg))
            pos = s.matrixIndex
        }
        problem.endIndex?.let { end ->
            val leg = matrix.duration(pos, end)
            maybeBreak(leg)
            t += leg
            driving += leg
            dist += matrix.distance(pos, end)
        }
        // Pause encore due si la tournée dépasse son heure au plus tôt.
        pendingBreaks.firstOrNull()?.let { b ->
            if (t > b.earliestStart) {
                breakStart = breakStart ?: t
                breakSec += b.durationSec
                t += b.durationSec
            }
        }
        return Schedule(
            timings = timings ?: emptyList(),
            totalDistance = dist,
            drivingSec = driving,
            serviceSec = service,
            waitingSec = waiting,
            breakSec = breakSec,
            endSec = t,
            hardViolations = hardViolations,
            hardLatenessSec = hardLate,
            softLatenessSec = softLate,
            capacityViolation = capacityViolation,
            precedenceViolations = precedence,
            breakStart = breakStart,
        )
    }

    /** Coût à minimiser : contraintes obligatoires d'abord, puis l'objectif du mode choisi. */
    fun cost(order: IntArray): Double {
        val s = simulate(order, collectTimings = true)
        return cost(s)
    }

    fun cost(s: Schedule): Double {
        val hard = 1e7 * s.hardViolations + 1e3 * s.hardLatenessSec +
            (if (s.capacityViolation) 1e8 else 0.0) + 1e8 * s.precedenceViolations
        var priorityTerm = 0.0
        for (t in s.timings) {
            val p = stops[indexById.getValue(t.stopId)].priority
            if (p != Priority.NORMAL) priorityTerm += t.serviceStart * if (p == Priority.URGENT) 0.5 else 0.2
        }
        val km = s.totalDistance / 1000.0
        val hours = s.endSec / 3600.0
        val base = when (problem.mode) {
            OptimizationMode.FASTEST -> s.endSec + 3.0 * s.softLatenessSec + priorityTerm
            OptimizationMode.SHORTEST -> s.totalDistance + 0.05 * s.endSec + 3.0 * s.softLatenessSec + 0.5 * priorityTerm
            OptimizationMode.ECONOMIC ->
                (km * problem.costPerKm + hours * problem.costPerHour) * 100 + 3.0 * s.softLatenessSec + 0.5 * priorityTerm
            OptimizationMode.DEADLINES -> 0.3 * s.endSec + 20.0 * s.softLatenessSec + 3.0 * priorityTerm
            OptimizationMode.BALANCED -> s.endSec + 0.1 * s.totalDistance + 5.0 * s.softLatenessSec + priorityTerm
            OptimizationMode.MANUAL -> 0.0
        }
        return hard + base
    }
}
