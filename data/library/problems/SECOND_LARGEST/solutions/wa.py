# Wrong: equal values count twice.
input()
values = sorted(map(int, input().split()))
print(values[-2] if len(values) > 1 else "NONE")
