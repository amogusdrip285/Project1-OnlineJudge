Một hàng rào có `n` tấm ván, tất cả màu trắng (màu 0). Hãy xử lý `q` lệnh: `1 l r c` sơn các tấm ván
từ `l` đến `r` bằng màu `c`; `2 l r` hỏi số màu lớn nhất trên các tấm ván từ `l` đến `r`.

### Dữ liệu vào
Dòng đầu gồm `n` và `q` (1 ≤ n, q ≤ 10^5). Mỗi dòng trong `q` dòng tiếp theo là một lệnh (1 ≤ l ≤ r
≤ n, 0 ≤ c ≤ 10^9). Có ít nhất một câu hỏi.

### Kết quả
Với mỗi câu hỏi, in đáp án trên một dòng.

> Chỉ ghi màu ở các nút lớn của cây phân đoạn, và truyền xuống các nút con khi cần xem bên trong.
