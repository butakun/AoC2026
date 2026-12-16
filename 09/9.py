import sys
from collections import deque
import numpy as np
from dijkstra import PriorityQueue


def nswe(B, i, j):
    idim, jdim = B.shape
    N, S, W, E = -1, -1, -1, -1
    if i > 0:
        if B[i-1, j] == "|" or B[i-1, j] == "F" or B[i-1, j] == "7":
            N = 1
        elif B[i-1, j] == ".":
            N = 0
    if i < idim-1:
        if B[i+1, j] == "|" or B[i+1, j] == "L" or B[i+1, j] == "J":
            S = 1
        elif B[i+1, j] == ".":
            S = 0
    if j > 0:
        if B[i, j-1] == "-" or B[i, j-1] == "L" or B[i, j-1] == "F":
            W = 1
        elif B[i, j-1] == ".":
            W = 0
    if j < jdim-1:
        if B[i, j+1] == "-" or B[i, j+1] == "7" or B[i, j+1] == "J":
            E = 1
        elif B[i, j+1] == ".":
            E = 0
    return N, S, W, E


def nswe_neighbors(n, s, w, e):
    N, S, W, E = -1, -1, -1, -1
    if n:
        if n == "|" or n == "F" or n == "7":
            N = 1
        elif n == ".":
            N = 0
    if s:
        if s == "|" or s == "L" or s == "J":
            S = 1
        elif s == ".":
            S = 0
    if w:
        if w == "-" or w == "L" or w == "F":
            W = 1
        elif w == ".":
            W = 0
    if e:
        if e == "-" or e == "7" or e == "J":
            E = 1
        elif e == ".":
            E = 0
    return N, S, W, E


def nswe_with_trace(B, trace, i, j):
    def mark_get(B_, trace_, i, j):
        """
        return trace_.get((i,j), B[i,j])
        """
        if (i, j) in trace_:
            idx = trace_.index((i, j))
            return trace_[idx+1]
        else:
            return str(B_[i, j])

    idim, jdim = B.shape
    N, S, W, E = -1, -1, -1, -1
    if i > 0:
        t = mark_get(B, trace, i-1, j)
        if t == "|" or t == "F" or t == "7":
            N = 1
        elif t == ".":
            N = 0
    if i < idim-1:
        t = mark_get(B, trace, i+1, j)
        if t == "|" or t == "L" or t == "J":
            S = 1
        elif t == ".":
            S = 0
    if j > 0:
        t = mark_get(B, trace, i, j-1)
        if t == "-" or t == "L" or t == "F":
            W = 1
        elif t == ".":
            W = 0
    if j < jdim-1:
        t = mark_get(B, trace, i, j+1)
        if t == "-" or t == "7" or t == "J":
            E = 1
        elif t == ".":
            E = 0
    return N, S, W, E


def repair(B):
    if B[0, 0] == ".":
        B[0, 0] = "F"
    if B[0, -1] == ".":
        B[0, -1] = "7"
    if B[-1, 0] == ".":
        B[-1, 0] = "L"
    if B[-1, -1] == ".":
        B[-1, -1] = "J"

    idim, jdim = B.shape

    while True:
        ij = np.stack(np.where(B == ".")).T.tolist()
        repaired = 0
        for i, j in ij:
            N, S, W, E = nswe(B, i, j)
            r = None
            #print(f"{i=},{j=},{N=},{S=},{W=},{E=}")
            if (N > 0 and S > 0) or (N >= 0 and S >=0 and W < 0 and E < 0):
                r = "|"
            elif (W > 0 and E > 0) or (W >= 0 and E >= 0 and N < 0 and S < 0):
                r = "-"
            elif (N > 0 and W > 0) or (N >= 0 and W >= 0 and S < 0 and E < 0):
                r = "J"
            elif (N > 0 and E > 0) or (N >= 0 and E >= 0 and S < 0 and W < 0):
                r = "L"
            elif (S > 0 and W > 0) or (S >= 0 and W >= 0 and N < 0 and E < 0):
                r = "7"
            elif (S > 0 and E > 0) or (S >= 0 and E >= 0 and N < 0 and W < 0):
                r = "F"
            if r:
                B[i, j] = r
                repaired += 1
        #print(f"{repaired=}")
        if repaired == 0:
            break


def cost(B):
    ms = {"|":2, "-":3, "F":5, "7":7, "L":11, "J":13}
    idim, jdim = B.shape

    total = 0
    for i in range(idim):
        for j in range(jdim):
            if B[i, j] == "." or B[i, j] == "#":
                continue
            pf = 1 + i + 1000 * j 
            total += pf * ms[B[i, j]]
    return total


def is_allowed(B, trace, i, j, mark, debug=False):
    assert mark != "." or mark != "#"

    N, S, W, E = nswe_with_trace(B, trace, i, j)
    if debug:
        print(f"DEBUG: {N=},{S=},{W=},{E=}")

    if mark == "|" and (N >= 0 and S >= 0 and W <= 0 and E <= 0):
        return True
    elif mark == "-" and (W >= 0 and E >= 0 and N <= 0 and S <= 0):
        return True
    elif mark == "J" and (N >= 0 and W >= 0 and S <= 0 and E <= 0):
        return True
    elif mark == "L" and (N >= 0 and E >= 0 and S <= 0 and W <= 0):
        return True
    elif mark == "7" and (S >= 0 and W >= 0 and N <= 0 and E <= 0):
        return True
    elif mark == "F" and (S >= 0 and E >= 0 and N <= 0 and W <= 0):
        return True
    return False


def candidate_marks_at(B, filled, i, j):
    idim, jdim = B.shape

    debug = False and i == 4 and j == 1

    n = None if i <= 0        else filled.get((i-1, j), B[i-1, j])
    s = None if i >= idim - 1 else filled.get((i+1, j), B[i+1, j])
    w = None if j <= 0        else filled.get((i, j-1), B[i, j-1])
    e = None if j >= jdim - 1 else filled.get((i, j+1), B[i, j+1])

    N, S, W, E = nswe_neighbors(n, s, w, e)
    vv = []
    if N >= 0 and S >=0 and W <= 0 and E <= 0:
        vv.append("|")
    if W >= 0 and E >= 0 and N <= 0 and S <= 0:
        vv.append("-")
    if N >= 0 and W >= 0 and S <= 0 and E <= 0:
        vv.append("J")
    if N >= 0 and E >= 0 and S <= 0 and W <= 0:
        vv.append("L")
    if S >= 0 and W >= 0 and N <= 0 and E <= 0:
        vv.append("7")
    if S >= 0 and E >= 0 and N <= 0 and W <= 0:
        vv.append("F")

    if debug:
        print(f"DEBUG:cand:{n=},{s=},{w=},{e=},{N=},{S=},{W=},{E=},{vv=}")
    return vv


def dump(B, trace=None, path=None):
    B_ = B.copy()
    if trace:
        trace = list(trace)
        while trace:
            i, j = trace.pop(0)
            mark = trace.pop(0)
            B_[i, j] = mark

    if path:
        f = open(path, "w")
    else:
        f = sys.stdout
    for l in B_.tolist():
        print("".join(l), file=f)


class Graph:
    def __init__(self, board):
        self.B = board

    def __getitem__(self, u):
        B, (idim, jdim) = self.B, self.B.shape
        i, j = u
        mark = B[i, j]
        if mark == "|":
            vv = [(i-1, j), (i+1, j)]
        elif mark == "-":
            vv = [(i, j-1), (i, j+1)]
        elif mark == "J":
            vv = [(i-1, j), (i, j-1)]
        elif mark == "L":
            vv = [(i-1, j), (i, j+1)]
        elif mark == "7":
            vv = [(i+1, j), (i, j-1)]
        elif mark == "F":
            vv = [(i+1, j), (i, j+1)]
        elif mark == ".":
            vv = []
        elif mark == "#":
            vv = []
        else:
            raise ValueError(f"{i=},{j=},{mark=}")
        return vv


def find_holes(B):
    dots = set(zip(*np.where(B == ".")))

    H = []
    while dots:
        u = dots.pop()
        Q = deque([u])
        h = set()
        while Q:
            u = Q.popleft()
            h.add(u)
            i, j = u
            for ii, jj in [(i+1, j), (i-1, j), (i, j+1), (i, j-1)]:
                if (ii, jj) in dots:
                    Q.append((ii, jj))
                    dots.remove((ii, jj))
        h = {(int(i), int(j)) for i, j in h}
        H.append(h)
    return H


def fill_hole(B, hole):
    cells = sorted(hole)              # row-major
    patterns = []
    filled = {}

    def rec(k):
        if k == len(cells):
            patterns.append(dict(filled))
            return
        i, j = cells[k]
        for mark in candidate_marks_at(B, filled, i, j):
            filled[(i, j)] = mark
            rec(k + 1)
            del filled[(i, j)]

    rec(0)
    return patterns


def fill_hole_old(B, hole):
    n_spots = len(hole)

    patterns = []
    Q = deque([(i, j, mark, {(i, j): mark}) for i, j in hole for mark in candidate_marks_at(B, {}, i, j)])
    failed = []
    while Q:
        u = Q.popleft()
        i, j, mark, filled = u
        if len(filled) == n_spots:
            patterns.append(filled)
            continue

        #print(f"FH:u: {i=},{j=},{mark=},{len(filled)=}")
        for ii, jj in [(i+1, j), (i-1, j), (i, j+1), (i, j-1)]:
            if (ii, jj) not in hole:
                continue
            if (ii, jj) in filled:
                continue
            debug = False and ii == 0 and jj == 4
            ok = False
            for mm in (cands := candidate_marks_at(B, filled, ii, jj)):
                ff = filled.copy()
                ff[(ii, jj)] = mm
                v = (ii, jj, mm, ff)
                Q.append(v)
                ok = True
            if not ok:
                ff = filled.copy()
                ff[(ii,jj)] = "*"
                failed.append((B, hole, ff))
                """
                print(f"no more possibilities? {ii=},{jj=},{cands=}")
                dump_hole(B, hole, ff)
                """

    if not patterns and failed:
        print("couldn't find any fill pattern")
        for B, hole, ff in failed:
            missing_spots = n_spots - len(ff)
            if missing_spots < 3:
                print(f"{missing_spots=}")
                dump_hole(B, hole, ff)
                print()

    return patterns


def follow_loop_from(B, i, j):
    G = Graph(B)
    start = (i, j)
    next_, current, prev = None, (i+1, j), start
    loop = [start]
    while True:
        loop.append(current)
        if current == start:
            break

        vv = G[current]
        print(f"{current=}, {vv=}")
        next_ = vv[0] if vv[1] == prev else vv[1]
        current, prev = next_, current

    return loop


def dump_hole(B, hole, filled):
    idim, jdim = B.shape
    ij = np.array([[i, j] for i, j in hole])
    imin, jmin = ij.min(axis = 0)
    imax, jmax = ij.max(axis = 0)

    if imin > 0:
        imin -= 1
    if imax < idim - 1:
        imax += 1
    if jmin > 0:
        jmin -= 1
    if jmax < jdim - 1:
        jmax += 1

    bg = B[imin:imax+1, jmin:jmax+1].copy()
    pattern = bg.copy()
    for (i, j), m in filled.items():
        i_ = i - imin
        j_ = j - jmin
        pattern[i_, j_] = m

    for i in range(bg.shape[0]):
        print("".join(bg[i, :]), "  ", "".join(pattern[i, :]))


def main(input):
    with open(input) as f:
        board = np.array([list(l.strip()) for l in f])
    dump(board)
    print()

    repair(board)
    dump(board)
    print(cost(board))
    dump(board, None, "repaired.txt")

    holes = find_holes(board)

    print(f"found {len(holes)} holes in the repaired board")

    patterns = []
    for ihole, hole in enumerate(holes):
        try:
            patterns_hole = fill_hole(board, hole)
            assert len(patterns_hole) > 0, ValueError(f"{ihole=}")
        except:
            raise
        print(f"{ihole=} has {len(patterns_hole)} patterns for fill")
        patterns.append(patterns)
    return

    for pattern in patterns:
        dump_hole(board, holes[0], patterns[0])
        print()

    B = board.copy()
    idim, jdim = B.shape
    N = idim * jdim
    for pattern in patterns:
        for (i, j), m in pattern.items():
            B[i, j] = m
        try:
            loop = follow_loop_from(B, 0, 0)
        except:
            raise
        if len(loop[:-1]) == N:
            print("found a good fill pattern")
            dump(B)
            break


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    main(args.input)
