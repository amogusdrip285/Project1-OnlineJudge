import sys

print(*(part.capitalize() for part in sys.stdin.readline().split()))
