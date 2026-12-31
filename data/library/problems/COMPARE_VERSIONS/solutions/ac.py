import sys

a, b = ([*map(int, s.split(".")), *[0] * 50][:50] for s in sys.stdin.read().split())
print("<" if a < b else ">" if a > b else "=")
