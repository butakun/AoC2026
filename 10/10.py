import numpy as np
from dijkstra import dijkstra

class Graph:
    def __init__(self, region):
        self.G = region

    def __getitem__(self, u):
        i, j, m = u
        idim, jdim = self.G.shape
        G = self.G

        vv = []
        if i > 0 and (mm := G[i-1, j]) != "#":
            vv += [(i-1, j, mm)]
        if i < idim - 1 and (mm := G[i+1, j]) != "#":
            vv += [(i+1, j, mm)]
        if j > 0 and (mm := G[i, j-1]) != "#":
            vv += [(i, j-1, mm)]
        if j < jdim - 1 and (mm := G[i, j+1]) != "#":
            vv += [(i, j+1, mm)]
        return vv

    def __contains__(self, u):
        i, j, m = u
        return self.G[i, j] == m


def solve(region):

    G = Graph(region)
    robots = list(zip(*np.where(region == "@")))

    count = 0
    for i, j in robots:
        start = (i, j, "@")
        is_goal = lambda u: u[2] == "S"
        path, distance, _ = dijkstra(G, start, is_goal)
        count += distance
        print(f"robot at {i=},{j=}, {distance=}")

    return count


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

    result = 1
    for r in regions:
        dump(r)
        count = solve(r)
        result *= count
    print(result)

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    main(args.input)
