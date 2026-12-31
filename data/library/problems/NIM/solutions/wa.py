# Wrong: guesses from the total number of stones.
for _ in range(int(input())):
    input()
    print("FIRST" if sum(map(int, input().split())) % 2 else "SECOND")
