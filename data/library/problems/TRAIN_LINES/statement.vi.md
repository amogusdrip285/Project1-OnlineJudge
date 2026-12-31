`m` tuyến tàu chạy dọc bờ biển. Tuyến `i` dừng ở mọi thị trấn từ `a_i` đến `b_i`, nên bạn có thể lên
xuống ở bất kỳ đâu trong khoảng đó. Với `q` chuyến đi từ thị trấn `x` đến thị trấn `y`: cần đi ít
nhất bao nhiêu chuyến tàu?

### Dữ liệu vào
Dòng đầu gồm `n`, `m` và `q` (2 ≤ n ≤ 10^5, 1 ≤ m, q ≤ 10^5). Mỗi dòng trong `m` dòng tiếp theo gồm
`a_i` và `b_i` (1 ≤ a_i < b_i ≤ n). Mỗi dòng trong `q` dòng tiếp theo gồm `x` và `y` (1 ≤ x < y ≤
n).

### Kết quả
Mỗi chuyến đi một dòng: số chuyến tàu ít nhất, hoặc `-1` nếu không thể.

> Từ mỗi thị trấn, đi một chuyến tàu thì xa nhất đến đâu? Sau đó chuẩn bị xem đi 2, 4, 8, … chuyến tàu
> thì đến được đâu.
