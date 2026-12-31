A border of a word is a beginning of the word that is also an ending of it, but not the whole word.
Find the lengths of all borders. For `abacaba` they are 1 and 3.

### Input
One word with at most 10^6 small letters.

### Output
The number of borders in the first line, and their lengths in growing order in the second line
(empty if there are none).

> The table of the Knuth–Morris–Pratt algorithm holds the longest border of every beginning. All
> shorter borders of the word are borders of its longest border.
