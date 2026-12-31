# Wrong: words with the same count stay in the order of the input.
import sys
from collections import Counter

for word, times in Counter(sys.stdin.read().split()[1:]).most_common():
    print(word, times)
