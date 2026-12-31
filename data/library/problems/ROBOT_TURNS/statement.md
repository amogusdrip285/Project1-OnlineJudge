A robot drives through a warehouse from `S` to `E`. Driving straight is easy, but every turn (left,
right or around) takes time. What is the smallest number of turns? The robot may start in any
direction. It cannot drive through shelves `#`.

### Input
The first line has `n` and `m` (1 ≤ n, m ≤ 300, `n · m` ≥ 2). Then come `n` lines with `m`
characters each: `.`, `#`, one `S` and one `E`.

### Output
The smallest number of turns, or `-1` if the robot cannot reach `E`.

> The state is a place together with a direction. Driving ahead costs 0, turning costs 1.
