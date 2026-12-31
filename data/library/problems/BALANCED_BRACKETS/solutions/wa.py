# Wrong: only counts the brackets.
s = input()
print("YES" if all(s.count(a) == s.count(b) for a, b in ("()", "[]", "{}")) else "NO")
