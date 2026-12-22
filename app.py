"""Check text contrast between two opaque sRGB colours."""
import argparse
import re


def luminance(code):
    if not re.fullmatch(r"#?[0-9a-fA-F]{6}", code):
        raise ValueError("expected six hexadecimal digits, optionally prefixed by #")
    rgb = bytes.fromhex(code.lstrip("#"))
    def linear(n):
        c = n / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return sum(w * linear(c) for w, c in zip((0.2126, 0.7152, 0.0722), rgb))


def ratio(a, b):
    dark, light = sorted((luminance(a), luminance(b)))
    return (light + 0.05) / (dark + 0.05)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("text")
    p.add_argument("background")
    args = p.parse_args()
    try:
        score = ratio(args.text, args.background)
        print(f"Contrast {score:.4f}:1")
        for label, minimum in [("Normal AA", 4.5), ("Large AA", 3), ("Normal AAA", 7)]:
            print(label, "PASS" if score >= minimum else "FAIL")
        if score < 4.5:
            best = max(("000000", "FFFFFF"), key=lambda c: ratio(c, args.background))
            print(f"Try #{best} text ({ratio(best, args.background):.2f}:1)")
    except ValueError as exc:
        p.error(str(exc))
