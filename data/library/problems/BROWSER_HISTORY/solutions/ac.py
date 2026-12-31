import sys

pages, at = ["home"], 0
for line in sys.stdin.read().split("\n")[1:]:
    if line.startswith("visit"):
        at += 1
        pages[at:] = [line.split()[1]]
    elif line == "back":
        at = max(0, at - 1)
    elif line == "forward":
        at = min(len(pages) - 1, at + 1)
    if line:
        print(pages[at])
