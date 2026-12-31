Bridges between `n` islands are painted red or blue. Walking over bridges of the same colour one
after the other is free, but every change of the colour costs one coin. The first bridge is always
free. How many coins do you need to get from island 1 to island `n`?

### Input
The first line has `n` and `m` (2 ≤ n ≤ 10^5, 0 ≤ m ≤ 10^5). Each of the next `m` lines has two
islands and the colour `R` or `B` of the bridge between them. Bridges can be used in both
directions.

### Output
The smallest number of coins, or `-1` if island `n` cannot be reached.

> The state is the island together with the colour of the last bridge.
