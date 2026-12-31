Trong một cây có `n` nút, có bao nhiêu cặp nút cách nhau đúng `k` cạnh?

### Dữ liệu vào
Dòng đầu gồm `n` và `k` (1 ≤ k ≤ n ≤ 50000). Mỗi dòng trong `n - 1` dòng tiếp theo gồm hai nút được
nối bởi một cạnh.

### Kết quả
Số cặp nút. Mỗi cặp chỉ tính một lần, không tính riêng cho từng chiều.

> Chọn một nút chia cây thành các phần có kích thước không quá một nửa. Đếm các cặp có đường đi qua
> nút đó, xoá nút, rồi lặp lại với từng phần.
