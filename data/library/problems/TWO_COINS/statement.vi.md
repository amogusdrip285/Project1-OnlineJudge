Bạn có số lượng không giới hạn các đồng xu mệnh giá `a` và `b`. Hãy tìm `x` và `y` không âm sao cho
`a·x + b·y = c`.

### Dữ liệu vào
Dòng đầu gồm `t` (1 ≤ t ≤ 10^5). Mỗi dòng trong `t` dòng tiếp theo gồm `a`, `b` và `c` (1 ≤ a, b ≤ 10^9, 0 ≤
c ≤ 10^18).

### Kết quả
Với mỗi trường hợp, in `x` và `y` với `x` nhỏ nhất có thể, hoặc `-1` nếu không có nghiệm.

> Thuật toán Euclid mở rộng tìm được một nghiệm. Các nghiệm khác có `x` chênh nhau một bội của
> `b / gcd(a, b)`. Hãy lấy số dư trước khi nhân.
