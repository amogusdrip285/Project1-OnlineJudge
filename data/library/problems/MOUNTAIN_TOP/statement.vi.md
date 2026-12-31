Độ cao dọc theo một con đường lúc đầu luôn tăng, sau đó luôn giảm. (Cũng có thể chỉ tăng hoặc chỉ
giảm.) Ở đây không thể xem hết các độ cao: `n` có thể rất lớn, và độ cao ở vị trí `x` là
`x · (a - x) + b · x`. Con đường cao nhất ở vị trí nào từ 1 đến `n`? Nếu hai vị trí cao bằng nhau,
hãy chọn vị trí nhỏ hơn.

### Dữ liệu vào
Một dòng gồm `n`, `a` và `b` (1 ≤ n ≤ 10^9, 0 ≤ a, b ≤ 10^9).

### Kết quả
Vị trí của điểm cao nhất.

> So sánh độ cao tại `x` và `x + 1`. Nếu đường đang đi lên ở đó thì đỉnh nằm bên phải `x`.
