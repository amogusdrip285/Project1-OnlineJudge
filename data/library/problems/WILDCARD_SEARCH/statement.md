A pattern and a text consist of the letters `a` to `z` and question marks. A question mark, in the
pattern or in the text, fits every letter. At which places of the text does the pattern fit?

### Input
The first line has the text, the second line the pattern. The text has at most 10^5 characters, and
the pattern is not longer than the text.

### Output
The number of places in the first line, and the places (counted from 1) in growing order in the
second line (empty if there are none).

> Give every letter a number and every question mark a 0. The pattern `p` fits exactly if the sum of
> `p · t · (p - t)^2` over all its letters is 0. Expand this into three polynomial products, with the
> pattern reversed.
