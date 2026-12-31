Một công viên có các lối đi một chiều giữa `n` địa điểm. Một địa điểm là an toàn nếu mọi chuyến đi
bắt đầu từ đó đều phải dừng lại vào lúc nào đó, vì đến một nơi không có lối ra. Hãy tìm mọi địa điểm
an toàn.

### Dữ liệu vào
Dòng đầu gồm `n` và `m` (1 ≤ n ≤ 10^5, 0 ≤ m ≤ 10^5). Mỗi dòng trong `m` dòng tiếp theo là một lối
đi từ `a` đến `b`.

### Kết quả
Dòng đầu là số địa điểm an toàn, dòng thứ hai là các địa điểm an toàn theo thứ tự tăng dần (để trống
nếu không có).

> Nơi không có lối ra là an toàn. Hãy đi ngược lại: một địa điểm trở nên an toàn khi mọi lối đi của nó
> đều dẫn đến nơi an toàn.
