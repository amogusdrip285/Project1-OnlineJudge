from string import ascii_lowercase as low
from string import ascii_uppercase as up

k = int(input()) % 26
print(input().translate(str.maketrans(low + up, low[k:] + low[:k] + up[k:] + up[:k])))
