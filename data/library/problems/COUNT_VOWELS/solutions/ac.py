import sys

line = sys.stdin.readline().lower()
print(sum(line.count(vowel) for vowel in "aeiou"))
