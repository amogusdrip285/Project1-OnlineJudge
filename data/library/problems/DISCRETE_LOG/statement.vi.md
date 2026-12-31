Hãy tìm `x ≥ 0` nhỏ nhất sao cho `a^x` chia cho số nguyên tố `p` có số dư là `b`.

### Dữ liệu vào
Dòng đầu gồm `t` (1 ≤ t ≤ 50). Mỗi dòng trong `t` dòng tiếp theo gồm `a`, `b` và `p` (2 ≤ p ≤ 10^9 + 7, `p`
là số nguyên tố, 1 ≤ a, b < p).

### Kết quả
Với mỗi trường hợp, in `x` trên một dòng, hoặc `-1` nếu không có.

> Hãy viết `x = i·s - j` với `s` gần căn bậc hai của `p`. Khi đó `a^(i·s) = b·a^j`: tính một vế cho mọi `j`
> rồi tra cứu vế kia.
