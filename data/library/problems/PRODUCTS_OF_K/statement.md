Choose `k` of `n` numbers in every possible way and multiply them. What is the sum of all these
products?

### Input
The first line has `n` and `k` (1 ≤ k ≤ n ≤ 5 · 10^4). The second line has `n` integers from 0 to
10^9.

### Output
The sum modulo 998244353.

> Look at `(1 + a_1 x)(1 + a_2 x) … (1 + a_n x)`: the answer is the coefficient of `x^k`. Multiply the
> factors in a balanced way: first both halves, then their product with a fast transform.
