import sys

longest = max(sys.stdin.readline().split(), key=len)
print(longest, len(longest))
