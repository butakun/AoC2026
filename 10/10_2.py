from collections import deque, defaultdict
from itertools import pairwise
import numpy as np
from dijkstra import dijkstra, a_star


def to_graph(R):
    robots = list(zip(*np.where(R == "@")))


class GraphBase:
    def is_goal(self, u):
        for i, j in u:
            if self.R[i, j] != self.shelter:
                return False
        return True

    def move_one_step(self, u, direction):
        moved = False
        u_new = []
        for bot in u:
            new_bot, bot_moved = self.bot_move_one_step(bot, direction)
            u_new.append(new_bot)
            #print(f"onestep:{bot=},{new_bot=},{bot_moved=}")
            if bot_moved:
                moved = True
        return tuple(u_new), moved

    def bot_move_one_step(self, bot, direction):
        increments = {"L": (0, -1), "R": (0, 1), "U": (-1, 0), "D": (1, 0)}
        di, dj = increments[direction]
        ii = bot[0] + di
        jj = bot[1] + dj
        if self.R[ii, jj] == "#":
            return bot, False
        return (ii, jj), True

    def distance_between(self, u, v):
        pu = np.array([bot for bot in u])
        pv = np.array([bot for bot in v])
        return int(np.abs(pv - pu).sum())

    def step_direction(self, u, v):
        pu = np.array([bot for bot in u])
        pv = np.array([bot for bot in v])
        d = pv - pu
        assert np.abs(d).max() == 1, ValueError(f"{pu=},{pv=},{d=},{np.abs(d).max()=}")
        if np.any(d[:, 0] == -1):
            return "U"
        if np.any(d[:, 0] == 1):
            return "D"
        if np.any(d[:, 1] == -1):
            return "L"
        if np.any(d[:, 1] == 1):
            return "R"
        assert False


class Graph(GraphBase):
    def __init__(self, region, bot="@", shelter="S"):
        self.R = region
        self.bot = bot
        self.shelter = shelter
        robots = [(int(i), int(j)) for i, j in zip(*np.where(self.R == bot))]
        self.shelters = [(int(i), int(j)) for i, j in zip(*np.where(self.R == shelter))]

        self.start_node = tuple([(i, j) for i, j in robots])
        self.next_sites = defaultdict(dict)  # u: {"L": (vl, 5), ...}

    def move_to_next_site(self, u, direction):
        sideways = ["L", "R"] if direction == "U" or direction == "D" else ["U", "D"]
        v = u
        next_site = None
        while not next_site:
            v, moved = self.move_one_step(v, direction)
            if not moved:
                break
            for sideway in sideways:
                v_s, moved_s = self.move_one_step(v, sideway)
                if moved_s:
                    next_site = v
                    break
        return next_site

    def build_graph_from(self, i, j):
        G = dict()
        Q = deque([(i, j)])
        visited = set()
        while Q:
            u = Q.popleft()
            assert u not in G
            G[u] = dict()
            visited.add(u)
            for direction, v in self.neighbors_from(*u).items():
                G[u][direction] = v
                if v not in visited:
                    Q.append(v)
        return G

    def neighbors_from(self, i, j):
        print(f"nei_fro: {i=},{j=}")
        R = self.R
        vv = dict()
        # L
        ii, jj = i, j
        if R[i, j-1] != "#":
            jj -= 1
        while True:
            if R[ii, jj-1] == "#":
                break
            if R[ii+1, jj] == "." or R[ii-1, jj] == ".":
                break
            jj -= 1
        if ii != i or jj != j:
            vv["L"] = (ii, jj)

        # R
        ii, jj = i, j
        if R[i, j+1] != "#":
            jj += 1
        while True:
            if R[ii, jj+1] == "#":
                break
            if R[ii+1, jj] == "." or R[ii-1, jj] == ".":
                break
            jj += 1
        if ii != i or jj != j:
            vv["R"] = (ii, jj)

        # U
        ii, jj = i, j
        if R[i-1, j] != "#":
            ii -= 1
        while True:
            if R[ii-1, jj] == "#":
                break
            if R[ii, jj-1] == "." or R[ii, jj+1] == ".":
                break
            ii -= 1
        if ii != i or jj != j:
            vv["U"] = (ii, jj)

        # D
        ii, jj = i, j
        if R[i+1, j] != "#":
            ii += 1
        while True:
            if R[ii+1, jj] == "#":
                break
            if R[ii, jj-1] == "." or R[ii, jj+1] == ".":
                break
            ii += 1
        if ii != i or jj != j:
            vv["D"] = (ii, jj)

        return vv

    def __getitem__(self, u):
        vv_with_dist = []
        if u in self.next_sites:
            vv_dict = self.next_sites[u]
            vv_with_dist = [(vv, dist) for vv, dist in vv_dict.values()]
            return vv_with_dist

        for direction in ["L", "R", "U", "D"]:
            next_site = self.move_to_next_site(u, direction)
            if next_site:
                dist = self.distance_between(next_site, u)
                v = (next_site, dist)
                self.next_sites[u][direction] = v
                vv_with_dist.append(v)

        return vv_with_dist

    def __contains__(self, u):
        return True

    def HFunc(self, u):
        d = 0
        for bot, shelter in zip(u, self.shelters):
            di = shelter[0] - bot[0]
            dj = shelter[1] - bot[1]
            d += abs(di) + abs(dj)
        return d

    def dump(self, u_overlay):
        R = self.R.copy()
        R[R == "@"] = "."
        for i, j in u_overlay:
            R[i, j] = "@"

        for i in range(R.shape[0]):
            print("".join(R[i, :]))


class GraphSimple(GraphBase):
    def __init__(self, region):
        self.bot = "@"
        self.shelter = "S"
        self.R = region
        robots = [(int(i), int(j)) for i, j in zip(*np.where(self.R == self.bot))]
        self.shelters = [(int(i), int(j)) for i, j in zip(*np.where(self.R == self.shelter))]
        self.start_node = tuple([(i, j) for i, j in robots])

    def __getitem__(self, u):
        vv = []
        for direction in ["L", "R", "U", "D"]:
            v, moved = self.move_one_step(u, direction)
            if moved:
                vv.append((v, 1))
        return vv

    def __contains__(self, u):
        return True

    def HFunc(self, u):
        #pu = np.array([bot for bot in u])
        #ps = np.array([s for s in self.shelters)
        dimax, djmax = 0, 0
        for bot, shelter in zip(u, self.shelters):
            di = shelter[0] - bot[0]
            dj = shelter[1] - bot[1]
            dimax = max(dimax, abs(di))
            djmax = max(djmax, abs(dj))
        return dimax + djmax


def solve(region, method="dijkstra"):

    G = GraphSimple(region)
    print(f"{G.start_node=}")
    print(f"{G.shelters=}")
    if method == "dijkstra":
        path, _ = dijkstra(G, G.start_node, lambda u: G.is_goal(u), with_weight=True, debug_freq=1000)
    else:
        path, _ = a_star(G, G.start_node, lambda u: G.is_goal(u), debug_freq=10000)

    n_instructions = len(path) - 1
    print(f"{path=}")
    print(f"{n_instructions=}")

    commands = ""
    for u1, u2 in pairwise(path):
        c = G.step_direction(u1, u2)
        commands += c
    print(f"{commands=}")

    return n_instructions

def dump(r):
    for i in range(r.shape[0]):
        print("".join(r[i, :].tolist()))


def main(input):

    with open(input) as f:
        regions = []
        region = []
        for l in f:
            l = l.strip()
            if not l:
                regions.append(np.array(region))
                region = []
            else:
                region.append(list(l))
        if region:
            regions.append(np.array(region))

    method = "a_star"
    result = 1
    for region in regions:
        count = solve(region, method)
        result *= count
    print(result)

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    main(args.input)
