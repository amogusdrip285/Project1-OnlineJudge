Phải chuyển `k` thùng hàng từ thị trấn 1 đến thị trấn `n`. Mỗi con đường một chiều chỉ chở được một
số thùng có hạn và có giá cho mỗi thùng. Tổng chi phí thấp nhất là bao nhiêu?

### Dữ liệu vào
Dòng đầu gồm `n`, `m` và `k` (2 ≤ n ≤ 200, 1 ≤ m ≤ 1000, 1 ≤ k ≤ 100). Mỗi dòng trong `m` dòng tiếp
theo gồm một con đường: từ `a`, đến `b`, nhiều nhất `r` thùng (1 ≤ r ≤ 100), giá `c` cho mỗi thùng
(0 ≤ c ≤ 10^6).

### Kết quả
Tổng chi phí thấp nhất, hoặc `-1` nếu không thể chuyển mọi thùng đến thị trấn `n`.

> Hãy gửi lần lượt từng thùng theo đường rẻ nhất. Gửi một thùng "ngược" qua con đường đã dùng thì được
> hoàn lại giá, nhờ vậy các thùng sau có thể sửa quyết định trước đó.
