# Wrong: reversing the whole order also reverses the names.
import sys

data = sys.stdin.read().split()[1:]
people = sorted(
    ((int(s), name) for name, s in zip(data[::2], data[1::2])), reverse=True
)
print("\n".join(f"{name} {score}" for score, name in people))
