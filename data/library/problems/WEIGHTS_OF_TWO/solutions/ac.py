import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
bits = f"0{n:b}"
print(*(1 << i for i, b in enumerate(reversed(bits)) if b == "1"))
i = bits.rindex("01")
tail = bits[i + 2 :]
print(int(bits[:i] + "10" + "0" * tail.count("0") + "1" * tail.count("1"), 2))
