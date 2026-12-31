# From the right: the stack holds the numbers that can still be an answer.
import sys

a = list(map(int, sys.stdin.read().split()[1:]))
stack = []
for i in range(len(a) - 1, -1, -1):
    x = a[i]
    while stack and stack[-1] <= x:
        stack.pop()
    a[i] = stack[-1] if stack else -1
    stack.append(x)
print(*a)
