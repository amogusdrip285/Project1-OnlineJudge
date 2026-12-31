Add all divisors of `n` except `n` itself. If the sum equals `n`, the number is perfect, like 6 = 1
+ 2 + 3. If the sum is smaller, `n` is poor; if it is larger, `n` is rich.

### Input
One integer `n` (1 ≤ n ≤ 10^12).

### Output
`PERFECT`, `POOR` or `RICH`.

> Divisors come in pairs: with `d` you also find `n / d`. So it is enough to try `d` up to √n.
