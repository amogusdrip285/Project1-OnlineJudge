import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


asked = read(read(1)[0])
play = [None, (False, 0)]
for n in range(2, max(asked) + 1):
    after = [play[n - d] for d in range(1, n) if n % d == 0]
    lost = [moves for won, moves in after if not won]
    play.append(
        (True, min(lost) + 1) if lost else (False, max(moves for _, moves in after) + 1)
    )
for n in asked:
    won, moves = play[n]
    print("FIRST" if won else "SECOND", moves)
