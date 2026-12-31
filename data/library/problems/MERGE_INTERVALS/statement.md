A room is booked for `n` time slots. Slots that overlap or touch, like 1–3 and 3–5, belong together. Merge
them until no two slots touch.

### Input
The first line has `n` (1 ≤ n ≤ 10^5). Each of the next `n` lines has the start `a` and the end `b` of a
slot (0 ≤ a < b ≤ 10^9).

### Output
The first line has the number of merged slots. Then print each one, from the earliest to the latest.

> Sort the slots by their start. Each new slot either makes the last one longer or starts a new one.
