import numpy as np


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


def main(input):
    with open(input) as f:
        board = np.array([list(l.strip()) for l in f])
    print(board)

    repair(board)
    print(board)

    print(cost(board))

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    main(args.input)
