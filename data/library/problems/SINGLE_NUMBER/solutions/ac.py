alone = set()
input()
for x in map(int, input().split()):
    alone ^= {x}
print(alone.pop())
