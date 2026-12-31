import sys
from collections import Counter

count = Counter(sys.stdin.read().split()[1:])
for word, times in sorted(count.items(), key=lambda item: (-item[1], item[0])):
    print(word, times)
