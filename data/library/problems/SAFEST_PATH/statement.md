You walk through a city from the upper left to the lower right field, moving up, down, left or
right. Thieves stand on some fields `T`. The safety of a way is the smallest distance between any
field of the way and any thief, where the distance is the difference of the rows plus the difference
of the columns. How safe can a way be?

### Input
The first line has `n` and `m` (1 ≤ n, m ≤ 400). Then come `n` lines with `m` characters each: `.`
or `T`. There is at least one thief. You may also walk over fields with a thief.

### Output
The largest possible safety.

> First find the distance to the nearest thief for every field, starting from all thieves at once.
> Then search for the best limit.
