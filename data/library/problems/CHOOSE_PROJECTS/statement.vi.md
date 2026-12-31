Một công ty có thể nhận `n` dự án. Dự án `i` thu về `p[i]` đồng xu nhưng cần một số máy móc. Máy `j` tốn
`c[j]` đồng xu để mua một lần, sau đó dùng được cho mọi dự án. Hãy chọn các dự án để lợi nhuận lớn nhất.

### Dữ liệu vào
Dòng đầu gồm `n` và `m`, số dự án và số máy (1 ≤ n, m ≤ 100). Dòng thứ hai gồm `p[1], …, p[n]`, dòng thứ ba
gồm `c[1], …, c[m]`, tất cả từ 1 đến 10^9. Dòng thứ `i` trong `n` dòng tiếp theo mô tả dự án `i`: số máy `k`
mà dự án cần (0 ≤ k ≤ m), rồi đến `k` số hiệu khác nhau của các máy.

### Kết quả
Lợi nhuận lớn nhất. Kết quả là 0 nếu không có dự án nào đáng làm.

> Hãy bắt đầu với tổng thu của mọi dự án. Bạn mất phần thu của mỗi dự án bị bỏ và giá của mỗi máy phải mua: đó
> chính là lát cắt cực tiểu.
