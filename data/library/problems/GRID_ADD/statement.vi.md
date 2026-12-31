Một bảng `n` × `m` ô ban đầu toàn số 0. Mỗi bước cộng `x` vào mọi ô của một hình chữ nhật. Hãy in bảng sau
tất cả các bước.

### Dữ liệu vào
Dòng đầu gồm `n`, `m` và `q` (1 ≤ n, m ≤ 300, 1 ≤ q ≤ 10^5). Mỗi dòng trong `q` dòng tiếp theo gồm `a`, `b`,
`c`, `d` và `x`: hình chữ nhật gồm các hàng từ `a` đến `c` và các cột từ `b` đến `d` (1 ≤ a ≤ c ≤ n, 1 ≤ b ≤
d ≤ m, |x| ≤ 10^6).

### Kết quả
`n` hàng của bảng.

> Ở mỗi bước chỉ cần thay đổi bốn góc, rồi cộng dồn tất cả một lần ở cuối.
