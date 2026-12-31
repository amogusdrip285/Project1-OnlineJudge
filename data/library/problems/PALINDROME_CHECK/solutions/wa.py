# Wrong: forgets digits.
import sys

kept = [c for c in sys.stdin.readline().lower() if c.isalpha()]
print("YES" if kept == kept[::-1] else "NO")
