Tính `a^b mod m`, tức là số dư khi chia `a` luỹ thừa `b` cho `m`.

### Dữ liệu vào
Dòng đầu gồm `t` (1 ≤ t ≤ 5000). Mỗi dòng trong `t` dòng tiếp theo gồm `a`, `b` và `m` (0 ≤ a ≤
10^9, 0 ≤ b ≤ 10^18, 1 ≤ m ≤ 10^9). Quy ước `0^0` bằng 1.

### Kết quả
Với mỗi dòng, in giá trị của `a^b mod m`.

> Khi `b` chẵn, `a^b` là bình phương của `a^(b/2)`, nên chỉ cần khoảng 60 bước.
