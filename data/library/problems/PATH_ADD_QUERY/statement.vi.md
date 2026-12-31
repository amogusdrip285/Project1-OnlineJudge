Mỗi nút của cây có một giá trị, ban đầu là 0. Có hai loại sự kiện: `1 a b v` cộng `v` vào mọi nút trên đường
đi từ `a` đến `b` (tính cả hai đầu), và `2 a b` hỏi tổng các giá trị trên đường đi từ `a` đến `b`.

### Dữ liệu vào
Dòng đầu gồm `n` và `q` (1 ≤ n, q ≤ 10^5). Mỗi dòng trong `n - 1` dòng tiếp theo là một cành nối hai nút.
Mỗi dòng trong `q` dòng tiếp theo là một sự kiện (1 ≤ v ≤ 10^6).

### Kết quả
Với mỗi sự kiện loại 2, in đáp án trên một dòng.

> Phân rã nặng–nhẹ chia mỗi đường đi thành ít đoạn. Với mỗi đoạn, bạn cần thao tác "cộng vào đoạn" và "tổng
> của đoạn".
