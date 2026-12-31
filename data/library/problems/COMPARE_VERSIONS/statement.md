Version numbers like `1.10.2` are compared part by part, from left to right. Each part is a number,
so `1.10` is newer than `1.9`. Missing parts count as 0, so `2.0` equals `2`.

### Input
Two lines with one version number each. Every part has at most 9 digits, may have leading zeros, and
there are at most 50 parts.

### Output
`<` if the first version is older, `>` if it is newer, and `=` if they are equal.
