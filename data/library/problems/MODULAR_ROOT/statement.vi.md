Hãy tìm số `x ≥ 0` nhỏ nhất sao cho `x · x` và `a` có cùng số dư theo modulo số nguyên tố `p`.

### Dữ liệu vào
Dòng đầu gồm `t` (1 ≤ t ≤ 1000). Mỗi dòng trong `t` dòng tiếp theo gồm `a` và số nguyên tố `p` (2 ≤
p ≤ 10^9 + 7, 0 ≤ a < p).

### Kết quả
Mỗi câu hỏi một dòng: `x`, hoặc `-1` nếu không có số như vậy.

> `a^((p-1)/2)` cho biết có căn hay không. Nếu `p` chia 4 dư 3 thì chỉ một luỹ thừa là ra căn. Nếu
> không, hãy dùng thuật toán Tonelli–Shanks hoặc Cipolla. Căn thứ hai là `p - x`.
