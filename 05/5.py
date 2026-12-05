def build_ops(buttons):
    ops = []
    for b in buttons:
        if b.isdigit():
            op = lambda value, b_int=int(b), b_=b: b_int if value == 0 else int(str(value) + b_)
        elif b[0] == "*":
            op = lambda value, b_=int(b[1]): value * b_
        elif b[0] == "/":
            op = lambda value, b_=int(b[1]): value // b_
        elif b[1:3] == "->":
            op = lambda value, s=b[0], d=b[3]: int(str(value).replace(s, d))
        elif b == "oct":
            op = lambda value: int(oct(value)[2:])
        elif b == "bksp":
            op = lambda value: 0 if value < 10 else int(str(value)[:-1])
        else:
            raise ValueError(b)
        ops.append((b, op))

    return ops


def tree(ops, is_valid_and_leaf):
    visited = set()
    root = [0, 0, dict()]
    Q = [root]
    while Q:
        u = Q.pop(0)
        value, count, pushed = u
        for b, op in ops:
            new_value = op(value)

            if new_value in visited:
                continue

            new_node = [new_value, count + 1, {}]
            is_valid, is_leaf = is_valid_and_leaf(new_node[0], new_node[1])
            if is_valid:
                assert new_value <= 9999
                pushed[b] = new_node
                if not is_leaf:
                    Q.append(new_node)
                visited.add(new_value)

    return root, visited


def main(input):

    with open(input) as f:
        line = f.readline().strip()
        buttons = [b[1:-1] for b in line.split()]

    print(buttons)
    ops = build_ops(buttons)

    is_valid_and_leaf_1 = lambda value, count: (count <= 3, count == 3)
    is_valid_and_leaf_2 = lambda value, count: (value < 10000, False)

    root, visited = tree(ops, is_valid_and_leaf_1)
    print(sum(visited))

    root, visited = tree(ops, is_valid_and_leaf_2)
    print(sum(visited))


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    main(args.input)
