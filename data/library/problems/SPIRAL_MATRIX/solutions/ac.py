# Take the top row, turn the rest a quarter to the left, repeat.
n, m = map(int, input().split())
table = [input().split() for _ in range(n)]
out = []
while table:
    out += table[0]
    table = list(zip(*table[1:]))[::-1]
print(*out)
