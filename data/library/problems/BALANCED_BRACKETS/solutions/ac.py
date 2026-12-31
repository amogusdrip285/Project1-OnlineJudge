PARTNER = {")": "(", "]": "[", "}": "{"}
stack = []
balanced = True
for c in input().strip():
    if c in "([{":
        stack.append(c)
    elif not stack or stack.pop() != PARTNER[c]:
        balanced = False
        break
print("YES" if balanced and not stack else "NO")
