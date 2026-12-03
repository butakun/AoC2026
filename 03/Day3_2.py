import numpy as np


def read(path):
    with open(path) as f:
        forest = [[r == "#" for r in row.strip()] for row in f]
    return np.array(forest)


def main(forest, callback=None):
    idim, jdim = forest.shape

    count = 0
    for itl in range(idim):
        for jtl in range(jdim):
            if not forest[itl, jtl]:
                continue
            for itr in range(itl, idim):
                for jtr in range(jtl+1, jdim):
                    if not forest[itr, jtr]:
                        continue
                    # (di, dj) = vector from top-left to top-right
                    di = itr - itl
                    dj = jtr - jtl

                    # (ibl, jbl) = bottom-left = top-left + (dj, -di)
                    ibl = itl + dj
                    jbl = jtl - di
                    if ibl < 0 or ibl >= idim or jbl < 0 or jbl >= jdim:
                        continue
                    if not forest[ibl, jbl]:
                        continue

                    # (ibr, jbr) = bottom-right = bottom-left + (di, dj)
                    ibr = ibl + di
                    jbr = jbl + dj
                    if ibr < 0 or ibr >= idim or jbr < 0 or jbr >= jdim:
                        continue
                    if not forest[ibr, jbr]:
                        continue

                    print(f"{itl},{jtl} - {itr},{jtr} - {ibl},{jbl} - {ibr},{jbr}")
                    count += 1
                    if callback:
                        callback(((itl,jtl), (itr,jtr), (ibl,jbl), (ibr,jbr)))
    print(count)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    main(read(args.input))
