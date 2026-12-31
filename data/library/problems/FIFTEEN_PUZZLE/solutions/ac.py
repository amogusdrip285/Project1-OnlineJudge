import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


def reachable(n):
    goal = (*range(1, n * n), 0)
    seen, todo = {goal}, [goal]
    for a in todo:
        i = a.index(0)
        for j in (i - n, i + n, i - 1 if i % n else -1, i + 1 if (i + 1) % n else -1):
            if 0 <= j < n * n:
                b = [*a]
                b[i], b[j] = b[j], b[i]
                if tuple(b) not in seen:
                    seen.add(tuple(b))
                    todo.append(tuple(b))
    return seen


small = reachable(2)
for _ in range(read(1)[0]):
    n = read(1)[0]
    a = read(n * n)
    if n == 2:
        print("YES" if tuple(a) in small else "NO")
        continue
    # The usual rule: inversions without the hole, plus its row (from below) if n is even
    tiles = [x for x in a if x]
    odd, seen = len(tiles), set()
    for i in range(len(tiles)):
        if i not in seen:
            odd += 1
            while i not in seen:
                seen.add(i)
                i = tiles[i] - 1
    if n % 2 == 0:
        odd += n - 1 - a.index(0) // n
    print("YES" if odd % 2 == 0 else "NO")
