from collections import deque
import numpy as np
from dijkstra import dijkstra


def to_graph(R):
    robots = list(zip(*np.where(R == "@")))


class Graph:
    def __init__(self, region):
        self.R = region
        robots = [(int(i), int(j)) for i, j in zip(*np.where(self.R == "@"))]
        self.shelters = [(int(i), int(j)) for i, j in zip(*np.where(self.R == "S"))]

        graph = dict()
        for robot in robots:
            graph.update(self.build_graph_from(*robot))
        self.G = graph

        self.start_node = tuple([(i, j) for i, j in robots])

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
        G = self.G
        vv_with_weight = []
        vv_dict = {"L": [], "R": [], "U": [], "D": []}
        dist = 0
        for bot in u:
            for direction in ["L", "R", "U", "D"]:
                nei = G[bot]
                if direction in nei:
                    vv_dict[direction].append(nei[direction])
                else:
                    vv_dict[direction].append(bot)

        vv = []
        for k, v in vv_dict.items():
            v = tuple(v)
            if u == v:
                continue
            d = self.distance_between(u, v)
            vv.append((v, d))

        print(f"{vv=}")

        return vv

    def distance_between(self, u, v):
        pu = np.array([bot for bot in u])
        pv = np.array([bot for bot in v])
        return int(np.abs(pv - pu).max())

    def __contains__(self, u):
        return True

    def is_goal(self, u):
        for i, j in u:
            if self.R[i, j] != "S":
                return False
        return True


def solve(region):

    G = Graph(region)

    print(f"{G.start_node=}")
    path, distance, _ = dijkstra(G, G.start_node, lambda u: G.is_goal(u), with_weight=True)
    print(f"{path=}")
    print(f"{distance=}")
    return distance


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

    solve(regions[0])
    return
    result = 1
    for region in regions:
        count = solve(region)
        result *= count
    print(result)

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    main(args.input)
