You have a list of `k` words, each as often as you like. In how many ways can you write a given text
as a row of words from the list?

### Input
The first line has the text with at most 5000 small letters. The second line has `k` (1 ≤ k ≤ 10^5).
Each of the next `k` lines has a different word. All words together have at most 10^6 letters.

### Output
The number of ways modulo 1000000007.

> `ways[i]` counts the ways to write the text from letter `i` on. Walk through a trie of all words
> along the text: every end of a word gives another possibility.
