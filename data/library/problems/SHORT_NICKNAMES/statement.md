Every pupil gets a nickname: the shortest beginning of their name that no other name in the class
begins with. No name is the beginning of another one. Find all nicknames.

### Input
The first line has `n` (1 ≤ n ≤ 5000). Each of the next `n` lines has a name with 1 to 50 small
letters.

### Output
One nickname per line, in the order of the input.

> Put all names into a trie and count at each node how many names pass it. Follow a name until the
> count is 1.
