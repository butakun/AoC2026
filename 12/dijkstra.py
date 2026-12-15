import logging
import math
import logging
import heapq
from collections import defaultdict, deque
import itertools

#logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)


class PriorityQueue(object):
    
    def __init__(self):
        self._pq = []
        self._tasks = {}
        self._counter = itertools.count()
        self._removed_marker = "REMOVED"

    def push(self, task, priority):
        if task in self._tasks:
            self.remove_task(task)
        count = next(self._counter)
        entry = [priority, count, task]
        self._tasks[task] = entry
        heapq.heappush(self._pq, entry)

    append = push

    def remove_task(self, task):
        entry = self._tasks.pop(task)
        entry[-1] = self._removed_marker

    def pop(self):
        while self._pq:
            priority, count, task = heapq.heappop(self._pq)
            if task is not self._removed_marker:
                del self._tasks[task]
                return task
        raise IndexError("priority queue is empty")

    popleft = pop

    def __len__(self):
        return len(self._pq)


def backtrack(dest, came_from):
    path = [dest]
    while True:
        prev = came_from[path[-1]]
        if prev is None:
            break
        path.append(prev)
    return path


def dijkstra(G, src, f_is_goal, with_weight=False, debug_freq=-1):

    D = defaultdict(lambda:math.inf)
    D[src] = 0
    came_from = {src: None}

    pq = PriorityQueue()
    pq.push(src, priority=D[src])

    best_distance = None
    best = None

    dest = None
    iter = 0
    while True:
        try:
            u = pq.pop()
        except IndexError:
            break
        iter += 1
        assert u is not None
        logging.debug(f"iter {iter}: {u=}")

        if debug_freq > 0 and iter % debug_freq == 0:
            logging.debug(f"iter {iter}: {best_distance=}")

        if f_is_goal(u):
            d = D[u]
            if best_distance is None or d < best_distance:
                best_distance = d
                best = u
                logger.debug(f"found best so far: {u}, {u} at D = {d}")
        if u not in G:
            continue
        if with_weight:
            for v, weight in G[u]:
                dist_v = D[u] + weight
                if dist_v < D[v]:
                    D[v] = dist_v
                    came_from[v] = u
                    pq.push(v, priority=dist_v)
        else:
            for v in G[u]:
                logging.debug(f"iter {iter}: {v=}")
                weight = 1
                dist_v = D[u] + weight
                if dist_v < D[v]:
                    D[v] = dist_v
                    came_from[v] = u
                    pq.push(v, priority=dist_v)

    if best is None:
        return None, None

    logger.debug(f"{best_distance=}")
    path = backtrack(best, came_from)
    path.reverse()
    return path, best_distance


def a_star(G, src, f_is_goal, debug_freq=-1, vis_logger=None):
    pq = PriorityQueue()
    came_from = {src: None}

    gScore = defaultdict(lambda:math.inf)
    fScore = defaultdict(lambda:math.inf)
    
    gScore[src] = 0
    fScore[src] = G.HFunc(src)

    dest = None
    g_best = 0
    pq.push(src, priority=fScore[src])
    iter = 0
    while True:
        try:
            u = pq.pop()
        except IndexError:
            break
        iter += 1

        if debug_freq > 0 and iter % debug_freq == 0:
            logging.debug(f"iter {iter}: {g_best}, gScore[u] = {gScore[u]}, fScore[u] = {fScore[u]}")
        if vis_logger:
            vis_logger.inspecting(iter, u)

        if f_is_goal(u):
            logging.debug(f"reached dest {u}")
            dest = u
            if vis_logger:
                vis_logger.goal_reached(iter, dest, came_from, gScore[dest])
            break

        for v, weight in G[u]:
            g_temp = gScore[u] + weight
            if g_temp < g_best:
                g_best = g_temp
            if g_temp < gScore[v]:
                f_temp = g_temp + G.HFunc(v)
                gScore[v] = g_temp
                fScore[v] = f_temp
                came_from[v] = u
                pq.push(v, priority=f_temp)
                if vis_logger:
                    vis_logger.found_better(iter, v, came_from, g_temp)

    assert dest is not None
    path = [dest]
    while True:
        prev = came_from[path[-1]]
        if prev is None:
            break
        path.append(prev)

    path.reverse()
    return path, gScore[dest]
