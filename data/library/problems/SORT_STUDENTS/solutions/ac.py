import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


students = sorted(zip(data[1::2], map(int, data[2::2])))
students.sort(key=lambda student: student[1], reverse=True)
for name, _ in students:
    print(name)
