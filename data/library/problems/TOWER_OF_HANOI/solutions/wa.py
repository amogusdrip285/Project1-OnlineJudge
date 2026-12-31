# Wrong: always starts by moving to peg 3, which is right only for odd n.
def move(disks, source, target):
    if disks:
        spare = 6 - source - target
        move(disks - 1, source, spare)
        print(source, target)
        move(disks - 1, spare, target)


n = int(input())
print(2**n - 1)
move(n, 1, 3 if n % 2 else 2)
