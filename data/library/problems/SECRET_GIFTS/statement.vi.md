`n` người bạn mỗi người mang một món quà. Các món quà được trộn lẫn và mỗi người nhận một món. Có bao nhiêu
cách để không ai nhận lại món quà của chính mình?

### Dữ liệu vào
Một số nguyên `n` (1 ≤ n ≤ 10^6).

### Kết quả
Số cách, theo modulo 10^9 + 7.

> Gọi `d(n)` là đáp án. Người thứ `n` nhận quà của một người khác là `k`. Người `k` có thể nhận quà của `n`
> hoặc không: từ đó có công thức theo `d(n-1)` và `d(n-2)`.
