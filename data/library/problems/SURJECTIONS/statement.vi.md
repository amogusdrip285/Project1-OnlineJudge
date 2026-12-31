Xếp `n` món đồ chơi khác nhau vào `k` chiếc hộp khác nhau, không hộp nào trống. Có bao nhiêu cách?

### Dữ liệu vào
Một dòng gồm `n` và `k` (1 ≤ n ≤ 10^9, 1 ≤ k ≤ 10^5).

### Kết quả
Số cách theo modulo 1000000007.

> Có `k^n` cách nếu cho phép hộp trống. Hãy trừ đi các cách có một hộp nào đó trống, rồi cộng lại các
> cách có hai hộp nào đó trống, và cứ thế.
