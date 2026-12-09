from collections import deque
import numpy as np
from dijkstra import PriorityQueue


def nswe(B, trace, i, j):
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

    N, S, W, E = nswe(B, trace, i, j)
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


def is_no_hope(B, trace):
    pass

def Q_init(start_node):
    Q = deque([start_node])
    """
    Q = PriorityQueue()
    Q_push(Q, start_node)
    """
    return Q


def Q_push(Q, node):
    Q.append(node)
    """
    length = node[3]
    Q.push(node, -length)
    """


def Q_pop(Q):
    return Q.popleft()
    #return Q.pop()


def circuit(B):
    idim, jdim = B.shape
    B_ = B.copy()

    max_length = (B_ != "#").sum()
    #max_length = 33
    print(f"{max_length=}")

    start = (0, 0, str(B_[0, 0]), 1, ((0, 0), str(B_[0, 0])), None)
    Q = Q_init(start)
    max_length_so_far = 0
    save_timer = 0
    while Q:
        u = Q_pop(Q)

        i, j, mark, length, trace, came_from = u

        if length == max_length:
            goal = u
            break

        if length > max_length_so_far:
            goal = u
            max_length_so_far = length
            print(f"{max_length_so_far=}, {i=}, {j=}, {mark=}")
            """
            if length >= 2321:
                dump(B, goal[4], "best_so_far.txt")
                print("saved best_so_far")
            """
        else:
            save_timer += 1
            if save_timer > 10000:
                dump(B, goal[4], "best_so_far.txt")
                print("saved best_so_far")
                save_timer = 0

        #print(f"{i=},{j=},{mark=},{length=}<{max_length}")
        if mark == "|":
            candidates = [(i+1,j,"|"), (i+1,j,"J"), (i+1,j,"L"), (i-1,j,"|"), (i-1,j,"7"), (i-1,j,"F")]
        elif mark == "-":
            candidates = [(i,j-1,"-"), (i,j-1,"L"), (i,j-1,"F"), (i,j+1,"-"), (i,j+1,"J"), (i,j+1,"7")]
        elif mark == "J":
            candidates = [(i,j-1,"-"), (i,j-1,"L"), (i,j-1,"F"), (i-1,j,"|"), (i-1,j,"7"), (i-1,j,"F")]
        elif mark == "L":
            candidates = [(i,j+1,"-"), (i,j+1,"J"), (i,j+1,"7"), (i-1,j,"|"), (i-1,j,"7"), (i-1,j,"F")]
        elif mark == "7":
            candidates = [(i,j-1,"-"), (i,j-1,"L"), (i,j-1,"F"), (i+1,j,"|"), (i+1,j,"J"), (i+1,j,"L")]
        elif mark == "F":
            candidates = [(i+1,j,"|"), (i+1,j,"J"), (i+1,j,"L"), (i,j+1,"-"), (i,j+1,"J"), (i,j+1,"7")]
        else:
            raise ValueError(f"{mark=}")

        ii_jj_done = set()
        for ii, jj, next_mark in candidates:
            if (ii, jj) in ii_jj_done:
                continue
            if ii < 0 or ii >= idim or jj < 0 or jj >= jdim:
                continue
            if (ii, jj) in trace:
                continue
            if ii == start[0] and jj == start[1] and length < max_length - 1:
                continue

            exists = str(B_[ii, jj])
            if exists == "#":
                ii_jj_done.add((ii, jj))
                continue

            new_trace = list(trace)

            if exists != ".":
                new_trace.extend([(ii, jj), exists])
                Q_push(Q, (ii, jj, exists, length+1, tuple(new_trace), u))
                ii_jj_done.add((ii, jj))
                continue

            assert exists == "."
            new_trace.extend([(ii, jj), next_mark])

            debug = False and (i == 4 and j == 2)
            if debug:
                print(f"DEBUG:NB: {ii=},{jj=},{next_mark=}")
            if exists == next_mark or (exists == "." and is_allowed(B_, new_trace, ii, jj, next_mark, debug)):
                if debug:
                    print(f"DEBUG:NB:  ALLOWED")
                Q_push(Q, (ii, jj, next_mark, length+1, tuple(new_trace), u))
            elif exists != ".":
                if debug:
                    print(f"DEBUG:NB:  EXISTING {exists=}")
                Q_push(Q, (ii, jj, exists, length+1, tuple(new_trace), u))
            else:
                if debug:
                    print(f"DEBUG:NB:candidate {ii=},{jj=},{next_mark=} discarded")

    print(f"{len(Q)=}")
    print(f"{goal=}")

    u = goal
    while u:
        i, j, mark, _, _, u = u
        B_[i, j] = mark

    return goal, B_


def dump(B, trace, path):
    B_ = B.copy()
    if trace:
        trace = list(trace)
        while trace:
            i, j = trace.pop(0)
            mark = trace.pop(0)
            B_[i, j] = mark

    with open(path, "w") as f:
        for l in B_.tolist():
            print("".join(l), file=f)

def main(input):
    with open(input) as f:
        board = np.array([list(l.strip()) for l in f])
    print(board)

    repair(board)
    print(board)
    print(cost(board))

    dump(board, None, "repaired.txt")

    goal, B_ = circuit(board)
    print(B_)

    print(cost(B_))

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    main(args.input)
