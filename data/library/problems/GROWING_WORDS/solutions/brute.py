import sys

_, *words = sys.stdin.read().split()


def follows(a, b):
    return len(b) == len(a) + 1 and any(b[:i] + b[i + 1 :] == a for i in range(len(b)))


def chain(a):
    return 1 + max((chain(b) for b in words if follows(a, b)), default=0)


print(max(map(chain, words)))
