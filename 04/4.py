def check(code, pat):
    pat = list(pat)

    ip = 0
    for c in code:
        if c == "?":
            pass
        elif c == pat[ip]:
            pass
        elif pat[ip] == "?":
            pat[ip] = c
        else:
            return False, "".join(pat)

        ip += 1
        if ip == len(pat):
            ip = 0

    return True, "".join(pat)


def send(code):
    print(f"{code=}")

    code = list(code)

    pat_ = "?"
    while True:
        ok, pat = check(code, pat_)
        if ok:
            break
        pat_ += "?"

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
