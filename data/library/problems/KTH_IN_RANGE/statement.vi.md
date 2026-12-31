Với mỗi câu hỏi `l r k`: nếu sắp xếp các số ở vị trí từ `l` đến `r`, số đứng thứ `k` là số nào?

### Dữ liệu vào
Dòng đầu gồm `n` và `q` (1 ≤ n, q ≤ 50000). Dòng thứ hai gồm `n` số nguyên có giá trị tuyệt đối không quá
10^9. Mỗi dòng trong `q` dòng tiếp theo gồm `l`, `r` và `k` (1 ≤ l ≤ r ≤ n, 1 ≤ k ≤ r - l + 1).

### Kết quả
Với mỗi câu hỏi, in số tìm được trên một dòng.

> Hãy tìm kiếm nhị phân đáp án cho mọi câu hỏi cùng lúc. Ở mỗi vòng, thêm các số theo thứ tự tăng dần vào cây
> Fenwick và kiểm tra từng câu hỏi tại điểm giữa của nó.
