from functools import reduce


def main(inputpath):
    ids = [int(row.strip()) for row in open(inputpath)]

    freqs = {i: 0 for i in set(ids)}
    for i in ids:
        freqs[i] += 1

    id_freqs = sorted([(i, f) for i, f in freqs.items()], key=lambda v: v[1])
    id_freqs = [i for i, _ in id_freqs]

    r = reduce(lambda x, y: x * y, id_freqs[-3:])
    print(r)
    r = reduce(lambda x, y: x * y, id_freqs[:3])
    print(r)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    main(args.input)
