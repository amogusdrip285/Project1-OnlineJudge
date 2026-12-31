In postfix notation the operator comes after its two numbers: `3 4 + 2 *` means (3 + 4) · 2. No brackets are
needed. Compute the value of an expression.

### Input
One line with 1 to 10^5 tokens, separated by spaces. Each token is an integer (absolute value at most 1000)
or `+`, `-` or `*`. The expression is correct and all intermediate values have absolute value at most 10^18.

### Output
The value.

> Keep the numbers on a stack. An operator takes the last two numbers and puts the result back.
