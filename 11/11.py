def main(input):

    with open(input) as f:
        program = []
        for l in f:
            tokens = l.strip().split()
            print(tokens)
            if tokens[-4] == "if":
                if tokens[-2] == "<":
                    cond = lambda acc, v=int(tokens[-1]): (acc < v, f"acc < {v}")
                elif tokens[-2] == ">":
                    cond = lambda acc, v=int(tokens[-1]): (acc > v, f"acc > {v}")
                else:
                    assert False
            else:
                cond = lambda acc: (True, "True")

            if tokens[2] == "acc":
                op = lambda acc, v=int(tokens[4]): (acc + v, f"acc + {v}")
            elif tokens[4] == "acc":
                op = lambda acc, v=int(tokens[2]): (v - acc, f"{v} - acc")
            else:
                assert False

            program.append((op, cond))

    acc = 2026
    for op, cond in program:
        print(f"{acc=}", cond(acc), op(acc))
        if cond(acc)[0]:
            acc = op(acc)[0]
        print(acc)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    main(args.input)
