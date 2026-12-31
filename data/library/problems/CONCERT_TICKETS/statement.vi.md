Có `n` vé với các mức giá khác nhau. Khách đến lần lượt, mỗi người nói số tiền cao nhất mình muốn
trả. Mỗi khách nhận chiếc vé đắt nhất còn lại mà giá không vượt quá số tiền đó.

### Dữ liệu vào
Dòng đầu gồm `n` và `m` (1 ≤ n, m ≤ 10^5). Dòng thứ hai gồm giá của `n` vé, dòng thứ ba gồm mức tiền
của `m` khách theo thứ tự đến. Mọi số đều từ 1 đến 10^9.

### Kết quả
Mỗi khách một dòng: giá vé phải trả, hoặc `-1` nếu không có vé phù hợp.

> Trong C++, `multiset` tìm nhanh mức giá đầu tiên lớn hơn một giới hạn và cũng xoá nhanh một mức giá.
