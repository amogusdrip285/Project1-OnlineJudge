import sys

text, _, *words = sys.stdin.read().split()
for word in words:
    letters = iter(text)
    print("YES" if all(c in letters for c in word) else "NO")
