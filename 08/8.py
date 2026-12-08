import math

def main(input):
    with open(input) as f:
        lines = f.readlines()
        seed = lines[0].split()[-1]
        start = int(lines[1].split()[-1])
        length = int(lines[2].split()[-1])

    line = seed
    i = 0
    while len(line) < (start + length):
        l = line[i:i+i+1][::-1]
        print(line, l)
        line += l
        i += 1
    password = line[start-1:start-1+length]
    print(password)

    start += 100000000000000
    seed_length = len(seed)

    buf = seed + "".join([seed[i-1] for i in [1, 3, 2, 5, 4, 3]])
    print(f"{buf=}")

    def find_index_for_char_at(i, seed_length):
        j = i - seed_length
        row = int((1 + math.sqrt(1 - 4 * (1 - 2 * j))) / 2)
        ith_row = row * (row-1) // 2 + 1
        col = j - ith_row + 1
        k = row + (row - col)
        return k

    def find_char_at(i, buf, seed_length):
        k = i
        while True:
            k = find_index_for_char_at(k, len(seed))
            print(f"{i}-th char is the {k}-th char")
            if k < len(buf):
                break
        return buf[k-1]

    password = ""
    for i in range(length):
        c = find_char_at(start + i, buf, seed_length)
        password += c
        print(c)
    print(password)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    main(args.input)
