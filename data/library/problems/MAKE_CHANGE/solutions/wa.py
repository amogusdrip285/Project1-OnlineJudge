# Wrong: forgets the 200 note.
n = int(input())
notes = 0
for value in (500, 100, 50, 20, 10, 5, 2, 1):
    notes += n // value
    n %= value
print(notes)
