Các chuyến bay một chiều nối `n` thành phố. Chuyến bay thứ `i` tốn `w` đồng xu; nếu `w` âm thì bạn được nhận
thêm xu. Có chuyến đi vòng nào mà số xu nhận được nhiều hơn số xu phải trả, để có thể lặp lại mãi mãi không?

### Dữ liệu vào
Dòng đầu gồm `n` và `m` (1 ≤ n ≤ 1000, 1 ≤ m ≤ 5000). Mỗi dòng trong `m` dòng tiếp theo gồm `a`, `b` và `w`:
chuyến bay từ `a` đến `b` (|w| ≤ 10^9). Một chuyến bay có thể bắt đầu và kết thúc ở cùng một thành phố.

### Kết quả
`YES` nếu có, `NO` nếu không.

> Thuật toán Bellman-Ford: bắt đầu với khoảng cách 0 ở mọi nơi và cập nhật qua tất cả chuyến bay `n` lần. Nếu
> lượt cuối vẫn còn cải thiện được thì điều đó có nghĩa gì?
