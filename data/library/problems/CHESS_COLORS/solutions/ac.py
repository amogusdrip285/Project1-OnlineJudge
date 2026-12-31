import sys

a, b = sys.stdin.read().split()
board = {f"{c}{y}": (x + y) % 2 for x, c in enumerate("abcdefgh") for y in range(1, 9)}
print("YES" if board[a] == board[b] else "NO")
