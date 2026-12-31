y = int(input())
if y % 400 == 0:
    print("YES")
elif y % 100 == 0:
    print("NO")
else:
    print("YES" if y % 4 == 0 else "NO")
