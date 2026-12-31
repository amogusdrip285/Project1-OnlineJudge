import sys

a = sys.stdin.read().split()
lines = [
    *a,
    *map("".join, zip(*a)),
    a[0][0] + a[1][1] + a[2][2],
    a[0][2] + a[1][1] + a[2][0],
]
if "XXX" in lines:
    print("X")
elif "OOO" in lines:
    print("O")
else:
    print("OPEN" if "." in "".join(a) else "DRAW")
