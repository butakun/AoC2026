import numpy as np
from collections import defaultdict
from dijkstra import dijkstra


def main(input):

    with open(input) as f:
        G = defaultdict(set)
        for l in f:
            s, dd = l.split("-")
            dd = [int(d) for d in dd.split(",")]
            s = int(s)
            G[s].update(dd)
            for d in dd:
                G[d].add(s)

    corners = []
    for s, dd in G.items():
        if len(dd) == 2:
            corners.append(s)

    print(corners)

    start = corners[0]
    others = set(corners[1:])
    is_goal = lambda u: u in others

    corner1 = start

    path, distance, _ = dijkstra(G, start, is_goal)
    print(f"{start=}, {path=}, {distance=}")
    corner2 = path[-1]
    path12 = path.copy()

    mid12 = path[distance // 2]
    print(f"{mid12=}")

    others.remove(corner2)
    path, distance, _ = dijkstra(G, start, is_goal)
    print(f"{start=}, {path=}, {distance=}")
    corner4 = path[-1]
    path14 = path.copy()

    others.remove(corner4)
    corner3 = others.pop()
    is_goal = lambda u: u == corner4
    start = corner3
    path, distance, _ = dijkstra(G, start, is_goal)
    assert path[-1] == corner4
    path34 = path.copy()

    mid34 = path[distance // 2]
    print(f"{mid34=}")

    print(f"{corner1=},{corner2=},{corner3=},{corner4=}")

    start = mid12
    is_goal = lambda u: u == mid34
    path, distance, _ = dijkstra(G, start, is_goal)
    print(f"{path=},{distance=}")
    center = path[distance // 2]
    print(f"{center=}")

    # part 2
    GG = np.zeros((distance+1, distance+1), dtype=np.int32)
    for i, (s1, d1) in enumerate(zip(path12, reversed(path34))):
        path, distance, _ = dijkstra(G, s1, lambda u: u == d1)
        print(f"{s1=},{d1=},{distance=}")
        GG[i, :] = path

    ij123 = []
    for id in [1, 2, 3]:
        i, j = np.where(GG == id)
        ij123.append((int(i[0]), int(j[0])))
        print(i, j)
    print(f"{ij123=}")

    if GG.shape[0] == 3:
        pivot = 7
        xy123 = [(11, 20), (10, 22), (12, 20)]
    else:
        pivot = 2026
        xy123 = [(47, 30), (29, 59), (56, 35)]
    print(f"{xy123=}")

    i, j = np.where(GG == pivot)
    ip, jp = int(i[0]), int(j[0])
    print(f"{pivot=},{ip=},{jp=}")

    di = ij123[1][0] - ij123[0][0]
    dj = ij123[1][1] - ij123[0][1]
    dx = xy123[1][0] - xy123[0][0]
    dy = xy123[1][1] - xy123[0][1]
    print(f"{di=},{dj=},{dx=},{dy=}")

    assert abs(di) != abs(dj)  # then I'd be screwed.
    ij2xy = np.zeros((2, 2), dtype=np.int64)
    if abs(di) == abs(dx):
        # i -> +x or -x
        # j -> +y or -y
        ij2xy[0, 0] = di // dx
        ij2xy[1, 1] = dj // dy
    else:
        # i -> +y or -y
        # j -> +x or -x
        ij2xy[0, 1] = dj // dx
        ij2xy[1, 0] = di // dy
    print(f"{ij2xy=}")

    ij1 = np.array(ij123[0])
    ijp = np.array([ip, jp])
    dij1p = ijp - ij1
    xyp = xy123[0] + np.dot(ij2xy, dij1p)
    print(f"{xyp=}")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    main(args.input)
