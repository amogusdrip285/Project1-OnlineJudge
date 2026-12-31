Một khu vườn có `n` vị trí xếp thành hàng. Trồng cây ở vị trí `i` đem lại lợi nhuận `a_i` (có thể
âm). Hai cây không bao giờ được đứng cạnh nhau. Hãy trồng đúng `k` cây. Lợi nhuận lớn nhất là bao
nhiêu?

### Dữ liệu vào
Dòng đầu gồm `n` và `k` (1 ≤ n ≤ 10^5, 1 ≤ k ≤ (n + 1) / 2). Dòng thứ hai gồm các lợi nhuận `a_i` từ
-10^9 đến 10^9.

### Kết quả
Lợi nhuận lớn nhất.

> Mỗi cây trồng thêm đem lại phần lợi nhuận tăng thêm ít hơn cây trước. Vì vậy hãy cho mỗi cây tốn một
> khoản phí và bỏ quy tắc "đúng `k`". Tìm mức phí để phương án tốt nhất có `k` cây.
