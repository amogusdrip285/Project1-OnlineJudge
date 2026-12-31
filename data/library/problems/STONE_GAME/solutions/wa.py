# Wrong: both players are greedy.
input()
a = list(map(int, input().split()))
left, right, sign, lead = 0, len(a) - 1, 1, 0
while left <= right:
    if a[left] >= a[right]:
        lead += sign * a[left]
        left += 1
    else:
        lead += sign * a[right]
        right -= 1
    sign = -sign
print(lead)
