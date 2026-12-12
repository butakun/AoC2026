from collections import defaultdict
from itertools import combinations
import numpy as np
from dijkstra import dijkstra


class Room:
    def __init__(self, mun):
        self.G = mun

    def __getitem__(self, u):
        i, j = u
        G = self.G
        idim, jdim = G.shape
        vv = []
        if i > 0 and G[i-1, j] == ".":
            vv.append((i-1, j))
        if j > 0 and G[i, j-1] == ".":
            vv.append((i, j-1))
        if i < idim-1 and G[i+1, j] == ".":
            vv.append((i+1, j))
        if j < jdim-1 and G[i, j+1] == ".":
            vv.append((i, j+1))
        return vv

    def __contains__(self, u):
        return True

    def exits(self):
        G = self.G
        idim, jdim = G.shape
        i = np.where(G[:, 0] == ".")[0][0]
        L = (int(i), 0)
        i = np.where(G[:, -1] == ".")[0][0]
        R = (int(i), jdim-1)
        j = np.where(G[0, :] == ".")[0][0]
        U = (0, int(j))
        j = np.where(G[-1, :] == ".")[0][0]
        D = (idim-1, int(j))
        return L, R, U, D


class RecursiveRoom:
    """
    position: [(n1, i, j), (n2, i, j), ...] (i, j) on single-letter room "n1" , and so on
    """
    def __init__(self, M, paths):
        self.M = M 
        self.paths = paths  # (LRUD, distances between two sides of each element of M)

    def __getitem__(self, u):
        M = self.M
        idim, jdim = M.shape
        i, j, side = u  # (i, j) element and on side side, where side is 0|1|2|3 (L|R|U|D)
        src = M[i, j]
        lrud_s, dists_s = self.paths[src]

        vv = []
        # movements between one edge of an element to its neighboring element, so dist = 1
        if j > 0 and side == 0:  # i'm on side L
            dst = M[i, j-1]
            lrud_d, dist_d = self.paths[dst]
            if lrud_d[1] == lrud_s[0]:  # dst_R <- src_L connected
                vv.append(((i, j-1, 1), 1)) 
        if j < jdim - 1 and side == 1: # i'm on side R
            dst = M[i, j+1]
            lrud_d, dist_d = self.paths[dst]
            if lrud_d[0] == lrud_s[1]:  # dst_L <- src_R connected
                vv.append(((i, j+1, 0), 1))
        if i > 0 and side == 2:  # i'm on side U
            dst = M[i-1, j]
            lrud_d, dist_d = self.paths[dst]
            if lrud_d[3] == lrud_s[2]:  # dst_D <- src_U connected
                vv.append(((i-1, j, 3), 1))
        if i < idim - 1 and side == 3: # i'm on side D
            dst = M[i+1, j]
            lrud_d, dist_d = self.paths[dst]
            if lrud_d[2] == lrud_s[3]:  # dst_U <- src_D connected
                vv.append(((i+1, j, 2), 1))

        # movements withint an element, to one edge to another
        for side_d in [0, 1, 2, 3]:
            if side_d == side:
                continue
            if (d := dists_s[side_d]) is not None:
                vv.append(((i, j, side_d), d))

        return vv

def build_room_transitions(R):
    names = list(R.keys())

    # node = (name, side)
    # node: [
    #   (distL, distR, distU, distD),
    #   dist{dst: dist, ...}, {dst: dist, ...}, {dst: dist, ...}, {dst: dist, ...}
    #   ] # (internal transitions) (LRUD)

    name = names[0]
    side = 0
    src = (name, side)
    lrud_s, dist_s = R[name]

    # movements within an element, to one edge to another
    for side_d in [0, 1, 2, 3]:
        if side_d == side_s:
            continue
        if (d := dists_s[side_d]) is not None:
            internal[side_d] = d

    for side_s, side_d in [(0, 1), (1, 0), (2, 3), (3, 2)]:  # LRUD
        # movements between one edge of an element to its neighboring element, so dist = 1
        if side_s == 0:  # i'm on side L
            dst = M[i, j-1]
            lrud_d, dist_d = self.paths[dst]
            if lrud_d[1] == lrud_s[0]:  # dst_R <- src_L connected
                vv.append(((i, j-1, 1), 1)) 
        if j < jdim - 1 and side == 1: # i'm on side R
            dst = M[i, j+1]
            lrud_d, dist_d = self.paths[dst]
            if lrud_d[0] == lrud_s[1]:  # dst_L <- src_R connected
                vv.append(((i, j+1, 0), 1))
        if i > 0 and side == 2:  # i'm on side U
            dst = M[i-1, j]
            lrud_d, dist_d = self.paths[dst]
            if lrud_d[3] == lrud_s[2]:  # dst_D <- src_U connected
                vv.append(((i-1, j, 3), 1))
        if i < idim - 1 and side == 3: # i'm on side D
            dst = M[i+1, j]
            lrud_d, dist_d = self.paths[dst]
            if lrud_d[2] == lrud_s[3]:  # dst_U <- src_D connected
                vv.append(((i+1, j, 2), 1))

    pass


def build_transitions(M):
    #      \| /
    #       D3
    #       |  
    #       C2
    #\     /| \     /
    #-D1-C0-+--C1-D0-
    #/     \| /     \
    #       C3 
    #       |  
    #       D2  
    #      /| \
    CC = list(M.keys())  # all the rooms

    # Mundane distance order
    LR, UD, LU, LD, RU, RD = 0, 1, 2, 3, 4, 5
    T = defaultdict(dict)
    for C in CC:
        _, distances = M[C]
        T[(C, 0)][(C, 2)] = distances[LU]
        T[(C, 0)][(C, 1)] = distances[LR]
        T[(C, 0)][(C, 3)] = distances[LD]
        T[(C, 1)][(C, 2)] = distances[RU]
        T[(C, 1)][(C, 3)] = distances[RD]
        T[(C, 1)][(C, 0)] = distances[LR]
        T[(C, 2)][(C, 0)] = distances[LU]
        T[(C, 2)][(C, 1)] = distances[RU]
        T[(C, 2)][(C, 3)] = distances[UD]
        T[(C, 3)][(C, 0)] = distances[LD]
        T[(C, 3)][(C, 1)] = distances[RD]
        T[(C, 3)][(C, 2)] = distances[UD]
        for D in CC:
            T[(C, 0)][(D, 1)] = 1
            T[(C, 1)][(D, 0)] = 1
            T[(C, 2)][(D, 3)] = 1
            T[(C, 3)][(D, 2)] = 1
    return T


def mundane_transitions(rooms):
    M = dict()
    for name, (rec, mun) in rooms.items():
        print(f"{name=}")
        dump(rec)
        print()
        dump(mun)
        G = Room(mun)
        L, R, U, D = G.exits()
        print(L, R, U, D)

        idim, jdim = mun.shape
        im, jm = (idim + 1) // 2 - 1, (jdim + 1) // 2 - 1
        assert L == (im, 0) and R == (im, jdim-1) and U == (0, jm) and D == (idim-1, jm)

        distances = [None] * 6  # LR, UD, LU, LD, RU, RD
        path, dist = dijkstra(G, L, lambda u: u == R)
        if path:
            distances[0] = dist
        path, dist = dijkstra(G, U, lambda u: u == D)
        if path:
            distances[1] = dist
        path, dist = dijkstra(G, L, lambda u: u == U)
        if path:
            distances[2] = dist
        path, dist = dijkstra(G, L, lambda u: u == D)
        if path:
            distances[3] = dist
        path, dist = dijkstra(G, R, lambda u: u == U)
        if path:
            distances[4] = dist
        path, dist = dijkstra(G, R, lambda u: u == D)
        if path:
            distances[5] = dist
        distances = tuple(distances)
        print(distances)

        lrud = L[0], R[0], U[1], D[1]
        M[name] = (lrud, distances)
    return M


def dump(g):
    for l in g:
        print("".join(l))


def main(input):

    with open(input) as f:
        rooms = {}
        while True:
            name = f.readline()
            if not name:
                break
            name = name.strip().split()[-1][1:-2]
            f.readline()
            rec, mun = [], []
            for l in f:
                l = l.strip()
                if not l:
                    break
                rec.append(list(l))
            for l in f:
                l = l.strip()
                if not l:
                    break
                mun.append(list(l))
            rooms[name] = (np.array(rec), np.array(mun))
            f.readline()

    M = mundane_transitions(rooms)
    T = build_transitions(M)
    for u, vv in T.items():
        for v, d in vv.items():
            print(f"{u}->{v} = {d}")

    start = (0, 0, 0)  # i, j, level (0 = initial map)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    main(args.input)
