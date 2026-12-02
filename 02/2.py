from collections import defaultdict


def distance(instructions, steps):
    current = "r"
    distance = 0
    for i in instructions:
        distance += steps[current][i]
        current = i
    return distance


def main(instructions):

    code = "roygbvroygbv"
    steps = defaultdict(dict)
    for i, c1 in enumerate(code[:6]):
        for c2 in code[:6]:
            d = code[i+1:].index(c2) + 1
            steps[c1][c2] = d
    steps = dict(steps)

    print(distance(instructions, steps), instructions)

    best = ""
    for char in "rvbgyo":
        count = instructions.count(char)
        best += char * count
    print(distance(best, steps), best)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    if args.input.endswith(".txt"):
        instructions = open(args.input).readline().strip()
    else:
        instructions = args.input
    main(instructions)
