def tree(buttons, is_valid_and_leaf):
    visited = set()
    root = [0, 0, dict()]
    Q = [root]
    while Q:
        u = Q.pop(0)
        value, count, pushed = u
        #print(f"{value=},{count=},{pushed=}")
        for b in buttons:
            if b.isdigit():
                if value == 0:
                    new_value = int(b)
                else:
                    new_value = int(str(value) + b)
            elif b[0] == "*":
                new_value = value * int(b[1])
            elif b[0] == "/":
                new_value = value // int(b[1])
            elif b[1:3] == "->":
                s = b[0]
                d = b[3]
                new_value = int(str(value).replace(s, d))
            elif b == "oct":
                new_value = int(oct(value)[2:])
            elif b == "bksp":
                if value < 10:
                    new_value = 0
                else:
                    new_value = int(str(value)[:-1])
            else:
                raise ValueError(b)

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

    is_valid_and_leaf_1 = lambda value, count: (count <= 3, count == 3)
    is_valid_and_leaf_2 = lambda value, count: (value < 10000, False)

    root, visited = tree(buttons, is_valid_and_leaf_1)
    print(sum(visited))

    root, visited = tree(buttons, is_valid_and_leaf_2)
    print(sum(visited))



if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    main(args.input)
