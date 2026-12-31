A theatre row has the seats 1 to `n`. Guests arrive one by one, and each wants a certain seat. If it
is taken, the guest takes the next free seat to the right; after seat `n` the search goes on at seat
1. Which seat does each guest get?

### Input
The first line has `n` and `m` (1 ≤ m ≤ n ≤ 10^5). The second line has the `m` wishes in the order
of arrival.

### Output
One line with the seats of the guests.

> Taken seats that lie next to each other form a group. Each group remembers the free seat just after
> it.
