A search page knows `n` words. For each text that somebody types: how many of the words begin with it?

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 10^5). Then come `n` lines with one word each and `q` lines with
one typed text each. All consist of small English letters; the words together and the texts together have at
most 10^6 letters each. A word can occur several times and counts each time.

### Output
One line with the count for each text.

> Put all words into a tree of letters. Each node stores how many words pass through it.
