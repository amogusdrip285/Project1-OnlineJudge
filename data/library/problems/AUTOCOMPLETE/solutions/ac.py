import sys
from bisect import bisect_left

n, q, *lines = sys.stdin.read().split()
words = sorted(lines[: int(n)])
for typed in lines[int(n) :]:
    print(bisect_left(words, typed + "~") - bisect_left(words, typed))
