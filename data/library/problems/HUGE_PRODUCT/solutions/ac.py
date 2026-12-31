import sys

sys.set_int_max_str_digits(0)
lines = sys.stdin.read().split()


def number(s):
    # Halves instead of int(s), which is slow for very long numbers.
    return (
        int(s)
        if len(s) < 2000
        else number(s[: len(s) // 2]) * ten(len(s) - len(s) // 2)
        + number(s[len(s) // 2 :])
    )


powers = {}


def ten(k):
    if k not in powers:
        powers[k] = 10**k
    return powers[k]


def digits(x, k):
    if k < 2000:
        return str(x).zfill(k)
    high, low = divmod(x, ten(k // 2))
    return digits(high, k - k // 2) + digits(low, k // 2)


negative = sum(s[0] == "-" for s in lines) == 1
a, b = (s.lstrip("-") for s in lines)
product = digits(number(a) * number(b), len(a) + len(b)).lstrip("0") or "0"
print("-" * (negative and product != "0") + product)
