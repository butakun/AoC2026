def check(code, pat):
    code = list(code)
    pat = list(pat)

    ip = 0
    for ic, c in enumerate(code):
        if c == pat[ip]:
            ip += 1
            if ip == len(pat):
                ip = 0
        elif pat[ip] == "?":
            pat[ip] = c
            ip += 1
            if ip == len(pat):
                ip = 0
        elif c == "?":
            ip += 1
            if ip == len(pat):
                ip = 0
        else:
            return False, "".join(pat)

    return True, "".join(pat)


def send(code):
    print(f"{code=}")

    pat = "?"
    while True:
        ok, pat = check(code, pat)
        if ok:
            break
        pat = "?" * (len(pat) + 1)

    print(f"Found {pat=}")
    return pat


def main(input):

    with open(input) as f:
        codes = [r.strip() for r in f]

    result = 0
    for code in codes:
        pat = send(code)
        result += len(pat)
    print(f"{result=}")

    code = "".join(codes)
    pat = send(code)
    result = len(pat)
    print(f"{result=}")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    main(args.input)
