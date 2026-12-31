Trong một cây, mỗi cạnh có một độ dài. Có bao nhiêu cặp nút có khoảng cách không quá `k`?

### Dữ liệu vào
Dòng đầu gồm `n` và `k` (1 ≤ n ≤ 5 · 10^4, 0 ≤ k ≤ 10^9). Mỗi dòng trong `n - 1` dòng tiếp theo gồm
hai nút được nối với nhau và độ dài của cạnh (từ 1 đến 10^4).

### Kết quả
Số cặp nút khác nhau.

> Hãy lấy trọng tâm và sắp xếp khoảng cách từ mọi nút đến nó. Hai con trỏ đếm các cặp có tổng nhỏ. Trừ
> đi các cặp nằm trong cùng một phần, rồi làm tiếp với từng phần.
