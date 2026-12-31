Quản lý một dãy số và thực hiện hai loại thao tác:

- `1 l r x`: cộng `x` vào mọi số từ vị trí `l` đến vị trí `r`;
- `2 l r`: in tổng các số từ vị trí `l` đến vị trí `r`.

### Dữ liệu vào
Dòng đầu gồm `n` và `q` (1 ≤ n, q ≤ 50000). Dòng thứ hai gồm `n` số nguyên. Mỗi dòng trong `q` dòng
tiếp theo là một thao tác (1 ≤ l ≤ r ≤ n). Mọi giá trị có giá trị tuyệt đối không quá 10^6. Có ít
nhất một thao tác loại hai.

### Kết quả
Kết quả của mỗi thao tác loại hai, mỗi kết quả một dòng.

> Cây phân đoạn có thể ghi chú tại một nút ("cộng `x` cho mọi thứ bên dưới") và chỉ đẩy xuống khi
> cần đi sâu hơn. Dùng hai cây Fenwick cũng được.
