Take any of `n` numbers (perhaps none) and compute their XOR. Write down all different results in
growing order. Which number is at place `k`?

### Input
The first line has `n` and `q` (1 ≤ n, q ≤ 10^5). The second line has `n` integers from 0 to 10^18.
The third line has the `q` places `k` (1 ≤ k ≤ 10^18).

### Output
One line per question: the result at place `k`, or `-1` if there are fewer results. The first place
is always the 0.

> Build a basis in which each highest bit occurs in only one number. Then the binary digits of `k - 1`
> tell you directly which basis numbers to use.
