Draw a board with `n` rows and `m` columns of fields. Every field is a square of `k` times `k`
characters. The field in the upper left corner consists of `#`, its neighbours of `.`, and so on in
turns.

### Input
One line with `n`, `m` and `k` (1 ≤ n, m, k ≤ 20).

### Output
The board: `n · k` lines with `m · k` characters.

> The character at row `y` and column `x` belongs to the field `(y / k, x / k)`.
