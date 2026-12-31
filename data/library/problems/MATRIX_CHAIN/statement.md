To multiply a matrix with `a` rows and `b` columns by one with `b` rows and `c` columns, you need `a·b·c`
multiplications. For a product of several matrices, the order decides how many you need in total. Find the
best order for `n` matrices, where matrix `i` has `d[i-1]` rows and `d[i]` columns.

### Input
The first line has `n` (1 ≤ n ≤ 200). The second line has the `n + 1` numbers `d[0], …, d[n]`, from 1 to
1000.

### Output
The smallest total number of multiplications.

> Which multiplication is the last one? It joins two smaller products.
