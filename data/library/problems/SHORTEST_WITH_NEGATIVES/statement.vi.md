Một cửa hàng ghi lại tiền lãi trong `n` ngày; ngày kinh doanh kém thì lãi âm. Số ngày liên tiếp ít
nhất có tổng lãi ít nhất là `k` là bao nhiêu?

### Dữ liệu vào
Dòng đầu gồm `n` và `k` (1 ≤ n ≤ 10^5, 1 ≤ k ≤ 10^14). Dòng thứ hai gồm `n` số tiền lãi từ -10^9 đến
10^9.

### Kết quả
Số ngày ít nhất, hoặc `-1` nếu không thể.

> Hãy dùng tổng cộng dồn và một hàng đợi các điểm bắt đầu có thể. Một điểm bắt đầu có tổng cộng dồn
> lớn hơn một điểm sau nó là vô ích, và một điểm đã được dùng một lần thì không bao giờ tốt hơn nữa.
