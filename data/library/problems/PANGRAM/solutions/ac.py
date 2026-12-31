import sys

line = set(sys.stdin.readline().lower())
print("".join(c for c in "abcdefghijklmnopqrstuvwxyz" if c not in line) or "YES")
