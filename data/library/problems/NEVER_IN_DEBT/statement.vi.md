Bạn có `k` đồng xu. Trong mỗi vòng của `n` vòng chơi, bạn thắng hoặc thua đúng một đồng. Có bao
nhiêu diễn biến của `n` vòng để bạn không bao giờ có ít hơn 0 đồng và cuối cùng có đúng `e` đồng?

### Dữ liệu vào
Một dòng gồm `n`, `k` và `e` (1 ≤ n ≤ 10^6, 0 ≤ k, e ≤ 10^6).

### Kết quả
Số diễn biến theo modulo 1000000007.

> Trước hết hãy đếm mọi diễn biến. Với diễn biến xuống dưới 0, lấy đối xứng phần tính đến lần đầu chạm
> -1. Kết quả chính là các diễn biến bắt đầu từ `-k - 2`.
