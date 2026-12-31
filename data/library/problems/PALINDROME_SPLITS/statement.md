Cut a word into pieces so that every piece reads the same forwards and backwards. Show all ways.

### Input
One word with 1 to 16 small letters.

### Output
The number of ways in the first line. Then one line per way, with a `|` at each cut. Ways with a
shorter first piece come first; if the first pieces are equal, compare the second pieces in the same
way, and so on.

> Try every palindrome at the start of the word as the first piece, then solve the rest of the word in
> the same way.
