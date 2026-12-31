`k` người đứng ở các giao điểm khác nhau của một lưới có `n` hàng và `m` cột. Tất cả muốn đến rìa
của lưới (một giao điểm bất kỳ ở hàng hoặc cột đầu tiên hay cuối cùng). Họ đi dọc theo các đường của
lưới, và không giao điểm nào được hai người dùng, kể cả vào lúc khác nhau. Tất cả có thoát ra được
không?

### Dữ liệu vào
Dòng đầu gồm `n`, `m` và `k` (1 ≤ n, m ≤ 50, 1 ≤ k ≤ n · m). Mỗi dòng trong `k` dòng tiếp theo gồm
hàng và cột của một người.

### Kết quả
`YES` hoặc `NO`.

> Hãy tách mỗi giao điểm thành một lối vào và một lối ra, nối với nhau bằng một ống cỡ 1. Sau đó tìm
> luồng lớn nhất từ những người đến rìa.
