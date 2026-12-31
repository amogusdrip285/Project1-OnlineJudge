The temperature is measured once an hour. What is the longest time in a row in which the highest and
the lowest temperature differ by at most `d`?

### Input
The first line has `n` and `d` (1 ≤ n ≤ 10^5, 0 ≤ d ≤ 10^9). The second line has `n` temperatures
from -10^9 to 10^9.

### Output
The number of measurements in the longest such stretch.

> Move a window with two pointers. One queue keeps the candidates for the maximum of the window,
> another one those for the minimum.
