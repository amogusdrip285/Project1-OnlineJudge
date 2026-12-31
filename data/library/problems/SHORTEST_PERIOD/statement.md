A band was printed by repeating a pattern without gaps. The end of the band may cut the last copy short:
`abcabca` comes from `abc`. How short can the pattern be?

### Input
One word of 1 to 10^5 small English letters: the band.

### Output
The length of the shortest pattern.

> A pattern of length `p` fits exactly if the band without its first `p` letters is also a beginning of the
> band. The prefix function finds that.
