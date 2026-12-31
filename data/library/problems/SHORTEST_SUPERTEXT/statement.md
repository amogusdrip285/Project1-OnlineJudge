Find the shortest text that contains each of `n` given words as a piece of neighbouring letters. If
there are several, take the first one in alphabetical order.

### Input
The first line has `n` (1 ≤ n ≤ 12). Each of the next `n` lines has a word of at most 20 small
letters. No word is contained in another one.

### Output
The shortest text.

> The text is an order of the words in which neighbours overlap as much as possible. That is a
> travelling salesman problem. Build the text from the end, so that you can compare the results
> directly.
