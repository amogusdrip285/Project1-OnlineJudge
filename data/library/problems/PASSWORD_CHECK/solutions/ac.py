import re
import sys

s = sys.stdin.read().strip()
rules = ("[a-z]", "[A-Z]", "[0-9]", "[^a-zA-Z0-9]", "^.{8,}$")
print(sum(not re.search(rule, s) for rule in rules) or "STRONG")
