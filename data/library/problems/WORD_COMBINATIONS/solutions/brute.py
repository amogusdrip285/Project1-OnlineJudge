import sys

text, _, *words = sys.stdin.read().split()


def ways(rest):
    return sum(ways(rest[len(w) :]) for w in words if rest.startswith(w)) if rest else 1


print(ways(text) % 1000000007)
