from collections import defaultdict
from itertools import combinations, pairwise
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


class MundaneRoom:
    def __init__(self, room, T):
        self.G = room # e.g., [[9t99], [t929], ..., [22tt]]
        self.T = T 

    def __getitem__(self, u):
        T = self.T
        G = self.G
        idim, jdim = G.shape
        i, j, side = u  # (i, j) element and on side side, where side is 0|1|2|3 (L|R|U|D)
        C = str(G[i, j])
        t = T[(C, side)]
        vv = []
        if side == 0:
            if j > 0:
                D = str(G[i, j-1])
                vv.append(((i, j-1, 1), 1))
            if (d := t[(C, 1)]) is not None:
                vv.append(((i, j, 1), d))
            if (d := t[(C, 2)]) is not None:
                vv.append(((i, j, 2), d))
            if (d := t[(C, 3)]) is not None:
                vv.append(((i, j, 3), d))
        elif side == 1:
            if j < jdim-1:
                D = G[i, j+1]
                vv.append(((i, j+1, 0), 1))
            if (d := t[(C, 0)]) is not None:
                vv.append(((i, j, 0), d))
            if (d := t[(C, 2)]) is not None:
                vv.append(((i, j, 2), d))
            if (d := t[(C, 3)]) is not None:
                vv.append(((i, j, 3), d))
        elif side == 2:
            if i > 0:
                D = str(G[i-1, j])
                vv.append(((i-1, j, 3), 1))
            if (d := t[(C, 0)]) is not None:
                vv.append(((i, j, 0), d))
            if (d := t[(C, 1)]) is not None:
                vv.append(((i, j, 1), d))
            if (d := t[(C, 3)]) is not None:
                vv.append(((i, j, 3), d))
        elif side == 3:
            if i < idim-1:
                D = str(G[i+1, j])
                vv.append(((i+1, j, 2), 1))
            if (d := t[(C, 0)]) is not None:
                vv.append(((i, j, 0), d))
            if (d := t[(C, 1)]) is not None:
                vv.append(((i, j, 1), d))
            if (d := t[(C, 2)]) is not None:
                vv.append(((i, j, 2), d))
        return vv

    def __contains__(self, u):
        return True

    def is_goal_L(self, u):
        i, j, side = u
        return j == 0 and side == 0

    def is_goal_R(self, u):
        idim, jdim = self.G.shape
        i, j, side = u
        return j == jdim - 1 and side == 1

    def is_goal_U(self, u):
        i, j, side = u
        return i == 0 and side == 2

    def is_goal_D(self, u):
        idim, jdim = self.G.shape
        i, j, side = u
        return i == idim - 1 and side == 3


class RecursiveRoom:
    def __init__(self, level):
        self.level = level


PASSAGE_INDEX2LABEL = {0:"LR", 1:"UD", 2:"LU", 3:"LD", 4:"RU", 5:"RD"}
PASSAGE_LABEL2INDEX = {v: k for k, v in PASSAGE_INDEX2LABEL.items()}

def build_internal_transitions(M):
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
    # N.B. C0->D1 will be ignored, probably needed for east-west passages.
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
            pass
            #T[(C, 0)][(D, 1)] = 1
            #T[(C, 1)][(D, 0)] = 1
            #T[(C, 2)][(D, 3)] = 1
            #T[(C, 3)][(D, 2)] = 1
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


def expand_recursive_room(R1):
    idim, jdim = R1.shape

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

    names = list(rooms.keys())

    M = mundane_transitions(rooms)
    idim, jdim = next(iter(rooms.values()))[1].shape
    print(f"Each room ({idim}x{jdim}) allows the following transitions. (lr, ud, lu, ld, ru, rd)")
    for i, (name, (_, distances)) in enumerate(M.items()):
        print(f"{i}: Room {name}: {distances}")

    # Recursive, level=0 (no recursion)
    print("Internal transition for each mundane room")
    T = build_internal_transitions(M)
    for u, vv in T.items():
        for v, d in vv.items():
            print(f"{u}->{v} = {d}")

    level = 0
    R = [defaultdict(dict) for i in range(9)]
    for name in rooms:
        print(f"Room {name} ***")
        G = MundaneRoom(rooms[name][0], T)

        start_itor_L = lambda: ((i, 0, 0) for i in range(idim))
        start_itor_U = lambda: ((0, j, 2) for j in range(jdim))
        start_itor_D = lambda: ((idim-1, j, 3) for j in range(jdim))
        for itor, is_goal, label in [
                (start_itor_L, G.is_goal_R, "LR"),
                (start_itor_U, G.is_goal_D, "UD"),
                (start_itor_L, G.is_goal_U, "LU"),
                (start_itor_L, G.is_goal_D, "LD"),
                (start_itor_U, G.is_goal_R, "RU"),
                (start_itor_D, G.is_goal_R, "RD")
                ]:

            min_distance = np.inf
            min_path = None
            for start in itor():
                path, distance = dijkstra(G, start, is_goal, with_weight=True)
                if distance and distance < min_distance:
                    min_distance = distance
                    min_path = path
            if min_path:
                path_ = []
                for u, v in pairwise(min_path):
                    iu, ju, su = u
                    iv, jv, sv = v
                    vv_ = G[u]
                    d = [d for v_, d in vv_ if v_ == v][0]
                    susv = (su, sv)
                    if (iu, ju) == (iv, jv):
                        if  susv == (0, 1) or susv == (1, 0):
                            passage = "LR"
                        elif susv == (2, 3) or susv == (3, 2):
                            passage = "UD"
                        elif susv == (0, 2) or susv == (2, 0):
                            passage = "LU"
                        elif susv == (0, 3) or susv == (3, 0):
                            passage = "LD"
                        elif susv == (2, 1) or susv == (1, 2):
                            passage = "RU"
                        elif susv == (3, 1) or susv == (1, 3):
                            passage = "RD"
                        else:
                            raise ValueError(f"{u}-{v}")
                        node = (str(G.G[iu,ju]), passage)
                        path_.append(node)
                path_str = "-".join([f"{rom}({passage}))" for rom, passage in path_])
                R[level][name][label] = (min_distance, path_)

                print(f"{label}:best path: dist={min_distance}, {min_path[0]}->{min_path[-1]} | {path_str}")
            else:
                print(f"{label}:no passage")

    for k, vv in R[level].items():
        print(f"{level=}:{k}: {vv}")

    # Recursion
    def recursive_passage(level, room, passage):
        """e.g., level = 1, room = "K", passage = "LU" """
        if level == 8:
            try:
                d = R[0][room][passage][0]
            except KeyError:
                raise KeyError(f"{room=}, {passage=}, {R[0][room]=}")
            print(f"returnning mundane distane: {level=}, {room=}, {passage=}, {d=}")
            return d

        if room in R[level] and passage in R[level][room]:
            print(f"{level=},{room=},{passage=} already computed = {R[level][room][passage]=}")
            return R[level][room][passage][0]

        path = R[0][room][passage][1]

        total_distance = 0
        for room_, passage_ in path:
            d = recursive_passage(level + 1, room_, passage_)
            total_distance += d
            print(f"computed {room_=} of {room=} at {level=}, {passage_=}, {d=}")
        total_distance += len(path) - 1

        R[level][room][passage] = (total_distance, path)

        return total_distance

    print("\n**** RECURSION ****\n")
    _, path0 = R[0]["T"]["LR"]

    total = 0
    for room, passage in path0:
        d = recursive_passage(1, room, passage)
        total += d
        print(f"1:{room}({passage}) {d=}")
    total += len(path0) - 1
    print(total)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    main(args.input)
