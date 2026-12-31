from functools import cache

s, t = input(), input()


@cache
def cost(i, j):
    if i == 0 or j == 0:
        return i + j
    if s[i - 1] == t[j - 1]:
        return cost(i - 1, j - 1)
    return 1 + min(cost(i - 1, j - 1), cost(i - 1, j), cost(i, j - 1))


print(cost(len(s), len(t)))
