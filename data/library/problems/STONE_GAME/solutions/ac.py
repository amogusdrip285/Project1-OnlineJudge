input()
a = list(map(int, input().split()))
lead = a[:]
for length in range(1, len(a)):
    lead = [
        max(x - after, y - before)
        for x, after, y, before in zip(a, lead[1:], a[length:], lead)
    ]
print(lead[0])
