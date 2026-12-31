import sys

stack = []
for token in sys.stdin.read().split():
    if token in ("+", "-", "*"):
        b, a = stack.pop(), stack.pop()
        stack.append(a + b if token == "+" else a - b if token == "-" else a * b)
    else:
        stack.append(int(token))
print(stack[0])
