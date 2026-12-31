Mỗi chuyến bay có thời gian bay và giá vé. Bạn có `k` đồng xu. Tổng thời gian bay ngắn nhất từ thành
phố 1 đến thành phố `n` mà bạn đủ tiền trả là bao nhiêu?

### Dữ liệu vào
Dòng đầu gồm `n`, `m` và `k` (2 ≤ n ≤ 200, 0 ≤ m ≤ 2000, 0 ≤ k ≤ 500). Mỗi dòng trong `m` dòng tiếp
theo gồm `a`, `b`, thời gian `t` (1 ≤ t ≤ 10^6) và giá `c` (0 ≤ c ≤ 500) của một chuyến bay từ `a`
đến `b`.

### Kết quả
Tổng thời gian ngắn nhất, hoặc `-1` nếu không thể đến nơi.

> Hãy dùng thuật toán Dijkstra trên các cặp: thành phố và số đồng xu còn lại.
