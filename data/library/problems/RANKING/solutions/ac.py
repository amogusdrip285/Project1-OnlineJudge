import sys

data = sys.stdin.read().split()[1:]
people = sorted(zip(data[::2], map(int, data[1::2])))
people.sort(key=lambda person: person[1], reverse=True)  # stable: keeps names in order
print("\n".join(f"{name} {score}" for name, score in people))
