"""
rgbrgbrgbr
rgbrgbrgbr

?rv
?r?

o??v? ??y
o?yv? o?y

??bg ?v??
?vbg ?vb?

rvbgrvbg

??b?????
bbbbbbbb

???
rrr
"""

def check(code, pat):
    ip = 0
    for ic, c in enumerate(code):
        if c == pat[ip]:
            ip += 1
            if ip == len(pat):
                ip = 0
            print(f"{ic=},{ip=},{pat=}")
        elif pat[ip] == "?":
            pat = pat[:ip] + c + pat[ip+1:]
            ip += 1
            if ip == len(pat):
                ip = 0
            print(f"{ic=},{ip=},{pat=}")
        elif c == "?":
            ip += 1
            if ip == len(pat):
                ip = 0
            print(f"{ic=},{ip=},{pat=}")
        else:
            return False, pat, ic, ip

    return True, pat, None, None


def send(code):
    print(f"{code=}")

    pat = "?"
    while True:
        print(f"trying {pat=}")
        ok, pat, ic, ip = check(code, pat)
        print(ok, pat, ic, ip)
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


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    main(args.input)
