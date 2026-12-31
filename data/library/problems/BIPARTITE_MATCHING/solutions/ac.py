# Look for a chain of swaps, layer by layer, for each person.
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n, m = data[:2]
can = [[] for _ in range(n + 1)]
for a, b in zip(data[3::2], data[4::2]):
    can[a].append(b)
doer = [0] * (m + 1)
task_of = [0] * (n + 1)
done = 0
for start in range(1, n + 1):
    came_from = {}
    people = [start]
    free = 0
    for person in people:
        for task in can[person]:
            if task not in came_from:
                came_from[task] = person
                if not doer[task]:
                    free = task
                    break
                people.append(doer[task])
        if free:
            break
    done += bool(free)
    while free:
        person = came_from[free]
        doer[free] = person
        task_of[person], free = free, task_of[person]
print(done)
