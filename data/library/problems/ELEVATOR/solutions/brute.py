import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, w = read(2)
people = read(n)


def rides(i, loads):
    if i == n:
        return len(loads)
    options = [rides(i + 1, [*loads, people[i]])]
    for j, load in enumerate(loads):
        if load + people[i] <= w:
            options.append(
                rides(i + 1, [*loads[:j], load + people[i], *loads[j + 1 :]])
            )
    return min(options)


print(rides(0, []))
