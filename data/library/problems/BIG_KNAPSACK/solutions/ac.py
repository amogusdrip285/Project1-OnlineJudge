n, w = map(int, input().split())
lightest = [0]
for _ in range(n):
    weight, value = map(int, input().split())
    size = len(lightest)
    lightest += [w + 1] * value
    taken = [w + 1] * value + [x + weight for x in lightest[:size]]
    lightest = list(map(min, lightest, taken))
print(max(value for value, weight in enumerate(lightest) if weight <= w))
