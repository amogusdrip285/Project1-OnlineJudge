# Without recursion: a tower of n disks repeats the moves for n - 1 disks, with the pegs renamed.
n = int(input())
moves = []
for disk in range(1, n + 1):
    # `moves` brings disk - 1 disks from 1 to 3. Rename the pegs for the way over and back.
    first = [((1, 3, 2)[a - 1], (1, 3, 2)[b - 1]) for a, b in moves]
    second = [((2, 1, 3)[a - 1], (2, 1, 3)[b - 1]) for a, b in moves]
    moves = [*first, (1, 3), *second]
print(len(moves))
print("\n".join(f"{a} {b}" for a, b in moves))
