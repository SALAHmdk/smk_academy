package com.smktech.livareo.domain.optimization

import com.smktech.livareo.domain.model.OptimizationMode
import com.smktech.livareo.domain.model.SequenceConstraint
import com.smktech.livareo.domain.model.TimeWindow
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.ensureActive
import kotlinx.coroutines.withContext
import kotlin.coroutines.coroutineContext

/**
 * Moteur d'optimisation embarqué (TSP avec fenêtres de temps, priorités, pauses, capacité,
 * enlèvements/livraisons, arrêts verrouillés et positions premier/dernier).
 *
 * Méthode : contrôles de faisabilité → insertion la moins coûteuse → recherche locale
 * (déplacement, échange, 2-opt) limitée dans le temps → retrait explicite des arrêts encore
 * incompatibles avec un créneau obligatoire (jamais en silence : ils sont listés avec une raison).
 * Il ne garantit pas l'optimum mathématique : il renvoie une bonne solution réalisable en
 * quelques secondes, y compris hors connexion avec une matrice en cache.
 */
class LocalOptimizer(
    private val clock: () -> Long = System::currentTimeMillis,
) : RouteOptimizer {
    override val name = "Moteur local Livaréo"

    override suspend fun optimize(problem: OptProblem): OptResult = withContext(Dispatchers.Default) {
        val ctx = coroutineContext
        solve(problem) { ctx.ensureActive() }
    }

    fun solve(problem: OptProblem, checkCancelled: () -> Unit = {}): OptResult {
        val t0 = clock()
        val deadline = t0 + problem.timeLimitMs
        val stops = problem.stops
        val m = problem.matrix
        val eval = ScheduleEvaluator(problem)
        val unassigned = mutableListOf<Unassigned>()
        val excluded = HashSet<Int>()
        val notes = mutableListOf<String>()
        val ids = stops.map { it.id }.toSet()
        fun clockText(sec: Int) = TimeWindow.fmt(problem.departureMinuteOfDay + sec / 60)

        // 1. Contrôles individuels.
        stops.forEachIndexed { i, s ->
            when {
                !m.reachable(problem.startIndex, s.matrixIndex) || !m.reachable(s.matrixIndex, problem.startIndex) -> {
                    excluded += i
                    unassigned += Unassigned(s.id, UnassignedReason.NO_ROUTE, "Le calculateur d'itinéraire ne trouve aucune route vers ce point.")
                }
                s.windowStart != null && s.windowEnd != null && s.windowStart > s.windowEnd -> {
                    excluded += i
                    unassigned += Unassigned(s.id, UnassignedReason.INVALID_WINDOW, "Début ${clockText(s.windowStart)} après la fin ${clockText(s.windowEnd)}.")
                }
                s.hardWindow && s.windowEnd != null && m.duration(problem.startIndex, s.matrixIndex) > s.windowEnd -> {
                    excluded += i
                    val earliest = m.duration(problem.startIndex, s.matrixIndex)
                    unassigned += Unassigned(
                        s.id, UnassignedReason.WINDOW_UNREACHABLE,
                        "Arrivée au plus tôt vers ${clockText(earliest)} pour un créneau qui se termine à ${clockText(s.windowEnd)}.",
                    )
                }
                s.mustFollow != null && s.mustFollow !in ids -> {
                    excluded += i
                    unassigned += Unassigned(s.id, UnassignedReason.PRECEDENCE, "Enlèvement lié absent de la tournée.")
                }
            }
        }
        // 2. Capacité : les livraisons sont chargées au départ.
        problem.capacity?.let { cap ->
            var load = stops.indices.filter { it !in excluded && !stops[it].isPickup }.sumOf { stops[it].demand }
            if (load > cap) {
                val removable = stops.indices
                    .filter { it !in excluded && !stops[it].isPickup && !stops[it].locked && stops[it].demand > 0 }
                    .sortedWith(compareBy({ stops[it].priority.weight }, { -stops[it].demand }))
                for (i in removable) {
                    if (load <= cap) break
                    excluded += i
                    load -= stops[i].demand
                    unassigned += Unassigned(stops[i].id, UnassignedReason.CAPACITY, "Chargement prévu supérieur à la capacité ($cap).")
                }
            }
        }

        val active = stops.indices.filter { it !in excluded }
        if (problem.mode == OptimizationMode.MANUAL || active.size <= 1) {
            val order = active.toIntArray()
            val schedule = eval.simulate(order)
            if (schedule.hardViolations > 0) {
                notes += "${schedule.hardViolations} créneau(x) obligatoire(s) non respecté(s) dans l'ordre manuel."
            }
            return OptResult(
                order.map { stops[it].id }, unassigned, schedule, schedule,
                m.approximate, name, notes, clock() - t0,
            )
        }

        // 3. Groupes structurels.
        val locked = active.filter { stops[it].locked }.map { idx -> idx to active.indexOf(idx) }
        val first = active.filter { !stops[it].locked && stops[it].sequence == SequenceConstraint.FIRST }.toMutableList()
        val last = active.filter { !stops[it].locked && stops[it].sequence == SequenceConstraint.LAST }.toMutableList()
        val free = active.filter { !stops[it].locked && stops[it].sequence == SequenceConstraint.NONE }.toMutableList()
        val lockedList = locked.toMutableList()

        fun compose(freeOrder: List<Int>): IntArray {
            val seq = ArrayList<Int>(first.size + freeOrder.size + last.size + lockedList.size)
            seq += first; seq += freeOrder; seq += last
            for ((idx, pos) in lockedList.sortedBy { it.second }) seq.add(pos.coerceAtMost(seq.size), idx)
            return seq.toIntArray()
        }

        var freeOrder: List<Int>
        var schedule: Schedule
        var guard = 0
        while (true) {
            checkCancelled()
            val neighbors = neighborLists(free, problem)
            freeOrder = construct(free, neighbors, ::compose, eval, problem)
            freeOrder = localSearch(freeOrder, neighbors, ::compose, eval, deadline, checkCancelled)
            schedule = eval.simulate(compose(freeOrder))
            if (schedule.hardViolations == 0 || guard++ > stops.size) break
            // Retirer l'arrêt le plus en retard sur un créneau obligatoire (priorité la plus basse d'abord).
            val worst = schedule.timings
                .filter { t -> t.lateSec > 0 && stops.first { it.id == t.stopId }.hardWindow }
                .maxWithOrNull(compareBy({ -stops.first { s -> s.id == it.stopId }.priority.weight }, { it.lateSec }))
                ?: break
            val idx = stops.indexOfFirst { it.id == worst.stopId }
            free.remove(idx); first.remove(idx); last.remove(idx)
            lockedList.removeAll { it.first == idx }
            excluded += idx
            unassigned += Unassigned(
                worst.stopId, UnassignedReason.WINDOW_CONFLICT,
                "Retard prévu de ${(worst.lateSec + 59) / 60} min sur le créneau, compte tenu des autres arrêts.",
            )
        }
        val finalOrder = compose(freeOrder)
        // Ordre initial sur les mêmes arrêts : base du gain mesuré.
        val kept = finalOrder.toHashSet()
        val initial = eval.simulate(stops.indices.filter { it in kept }.toIntArray())
        if (schedule.capacityViolation) notes += "La charge dépasse la capacité à un moment de la tournée (enlèvements)."
        if (schedule.softLatenessSec > 0) notes += "Certains créneaux souhaités (flexibles) ne sont pas tenus."
        return OptResult(
            finalOrder.map { stops[it].id }, unassigned, schedule, initial,
            m.approximate, name, notes, clock() - t0,
        )
    }

    private fun neighborLists(free: List<Int>, p: OptProblem, k: Int = 16): Map<Int, List<Int>> {
        val m = p.matrix
        return free.associateWith { i ->
            val a = p.stops[i].matrixIndex
            free.asSequence().filter { it != i }
                .sortedBy { j -> val b = p.stops[j].matrixIndex; minOf(m.duration(a, b), m.duration(b, a)) }
                .take(k).toList()
        }
    }

    private fun construct(
        free: List<Int>,
        neighbors: Map<Int, List<Int>>,
        compose: (List<Int>) -> IntArray,
        eval: ScheduleEvaluator,
        p: OptProblem,
    ): List<Int> {
        val s = p.stops
        val m = p.matrix
        val sorted = free.sortedWith(
            compareBy<Int>({ s[it].windowEnd?.takeIf { _ -> s[it].hardWindow } ?: Int.MAX_VALUE })
                .thenByDescending { s[it].priority.weight }
                .thenByDescending { m.duration(p.startIndex, s[it].matrixIndex) }
                .thenBy { it },
        )
        val order = ArrayList<Int>(free.size)
        val position = HashMap<Int, Int>()
        for (stop in sorted) {
            val candidates: Collection<Int> = if (order.size <= 60) {
                (0..order.size).toList()
            } else {
                val set = sortedSetOf(0, order.size)
                neighbors[stop]?.forEach { nb -> position[nb]?.let { set += it; set += it + 1 } }
                set
            }
            var bestPos = order.size
            var bestCost = Double.MAX_VALUE
            for (pos in candidates) {
                order.add(pos, stop)
                val c = eval.cost(compose(order))
                order.removeAt(pos)
                if (c < bestCost) { bestCost = c; bestPos = pos }
            }
            order.add(bestPos, stop)
            position.clear()
            order.forEachIndexed { i, v -> position[v] = i }
        }
        return order
    }

    private fun localSearch(
        start: List<Int>,
        neighbors: Map<Int, List<Int>>,
        compose: (List<Int>) -> IntArray,
        eval: ScheduleEvaluator,
        deadline: Long,
        checkCancelled: () -> Unit,
    ): List<Int> {
        var order = start.toMutableList()
        var best = eval.cost(compose(order))
        val n = order.size
        if (n < 3) return order
        val span = if (n > 120) 40 else n
        var improved = true
        while (improved && clock() < deadline) {
            improved = false
            checkCancelled()
            // Déplacement d'un arrêt à côté d'un de ses voisins.
            for (stop in order.toList()) {
                if (clock() > deadline) break
                for (nb in neighbors[stop].orEmpty()) {
                    val from = order.indexOf(stop)
                    val nbPos = order.indexOf(nb)
                    for (target in intArrayOf(nbPos, nbPos + 1)) {
                        val cand = order.toMutableList()
                        cand.removeAt(from)
                        cand.add(if (target > from) target - 1 else target.coerceAtMost(cand.size), stop)
                        val c = eval.cost(compose(cand))
                        if (c + 1e-6 < best) { best = c; order = cand; improved = true; break }
                    }
                }
            }
            // 2-opt : inversion d'un segment.
            loop@ for (i in 0 until n - 1) {
                if (clock() > deadline) break
                for (j in i + 1 until minOf(n, i + span)) {
                    val cand = order.toMutableList()
                    cand.subList(i, j + 1).reverse()
                    val c = eval.cost(compose(cand))
                    if (c + 1e-6 < best) { best = c; order = cand; improved = true; continue@loop }
                }
            }
            // Échange de deux arrêts voisins géographiquement.
            for (stop in order.toList()) {
                if (clock() > deadline) break
                for (nb in neighbors[stop].orEmpty()) {
                    val a = order.indexOf(stop)
                    val b = order.indexOf(nb)
                    val cand = order.toMutableList()
                    cand[a] = nb; cand[b] = stop
                    val c = eval.cost(compose(cand))
                    if (c + 1e-6 < best) { best = c; order = cand; improved = true }
                }
            }
        }
        return order
    }
}
