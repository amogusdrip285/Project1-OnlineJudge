Kim của một chiếc đồng hồ tròn có các giờ từ 0 đến `m - 1` bắt đầu ở 0 và mỗi bước nhảy tới `a` giờ.
Sau bao nhiêu bước thì kim lần đầu tiên chỉ vào giờ `b`?

### Dữ liệu vào
Dòng đầu gồm `t` (1 ≤ t ≤ 10^4). Mỗi dòng trong `t` dòng tiếp theo gồm `a`, `b` và `m` (1 ≤ m ≤
10^18, 0 ≤ a, b < m).

### Kết quả
Mỗi câu hỏi một dòng: số bước nhỏ nhất `x ≥ 0`, hoặc `-1` nếu điều đó không bao giờ xảy ra.

> Bạn cần `a · x ≡ b` theo modulo `m`. Nếu `g = gcd(a, m)` không phải là ước của `b` thì không thể.
> Nếu không, hãy chia mọi thứ cho `g` và dùng nghịch đảo của `a`.
