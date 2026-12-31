Các số từ 1 đến `n` được lưu trong một cây tìm kiếm nhị phân. Số `i` được tra cứu `f_i` lần. Chi phí
tra cứu một số bằng độ sâu của nó, trong đó gốc có độ sâu 1. Tổng chi phí nhỏ nhất là bao nhiêu nếu
chọn cây tốt nhất?

### Dữ liệu vào
Dòng đầu gồm `n` (1 ≤ n ≤ 2000). Dòng thứ hai gồm các số `f_i` từ 0 đến 10^6.

### Kết quả
Tổng chi phí nhỏ nhất.

> Thử mọi gốc cho mọi đoạn cần khoảng `n^3` bước. Nhận xét của Knuth: gốc tốt nhất của một đoạn nằm
> giữa các gốc tốt nhất của hai đoạn ngắn hơn một phần tử.
