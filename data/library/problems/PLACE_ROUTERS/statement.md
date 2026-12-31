There are `n` houses along a straight road. You want to put `k` routers in `k` different houses so
that they disturb each other as little as possible: the distance between the two closest routers must
be as large as possible.

### Input
The first line has `n` and `k` (2 ≤ k ≤ n ≤ 50000). The second line has the `n` positions of the
houses, integers from 0 to 10^9 in any order. Several houses can share a position.

### Output
The largest possible distance between the two closest routers.

> Turn the question around: for a given distance `d`, how many routers fit? Then search for the largest
> `d` that works.
