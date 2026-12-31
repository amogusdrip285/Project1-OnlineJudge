A chain of words starts with any word of a list. Each next word comes from the one before by adding
one letter at any place: `a`, `at`, `cat`, `chat`. How long is the longest chain with words from the
list?

### Input
The first line has `n` (1 ≤ n ≤ 2000). Each of the next `n` lines has a different word with 1 to 20
small letters.

### Output
The number of words in the longest chain.

> Go through the words from short to long. Remove each letter once and look up the shorter word in a
> map.
