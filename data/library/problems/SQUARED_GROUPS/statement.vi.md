Hãy cắt một dãy `n` số thành các nhóm gồm những số liên tiếp. Một nhóm có tổng `s` tốn chi phí `s² + c`.
Tổng chi phí nhỏ nhất là bao nhiêu?

### Dữ liệu vào
Dòng đầu gồm `n` và `c` (1 ≤ n ≤ 10^5, 0 ≤ c ≤ 10^12). Dòng thứ hai gồm `n` số nguyên từ 0 đến 10^4.

### Kết quả
Tổng chi phí nhỏ nhất. Kết quả nằm trong phạm vi số nguyên 64 bit có dấu.

> Hãy viết chi phí khi nhóm cuối bắt đầu sau vị trí `j`. Với `j` cố định, đó là một đường thẳng theo tổng cộng
> dồn, nên bạn cần giá trị nhỏ nhất của nhiều đường thẳng.
