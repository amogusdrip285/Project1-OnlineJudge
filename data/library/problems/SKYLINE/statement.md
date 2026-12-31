`n` buildings stand along a street. Building `i` covers the street from `l_i` to `r_i` and has the
height `h_i`. Seen from far away, only their common outline is visible. Describe it by the places
where its height changes.

### Input
The first line has `n` (1 ≤ n ≤ 10^5). Each of the next `n` lines has `l_i`, `r_i` and `h_i` (0 ≤
l_i < r_i ≤ 10^9, 1 ≤ h_i ≤ 10^9).

### Output
The number of changes in the first line. Then one line for each change from left to right: the place
and the new height. The last height is 0.

> Walk from left to right and stop where a building begins or ends. Keep the heights of all buildings
> you are in, and look only at the largest.
