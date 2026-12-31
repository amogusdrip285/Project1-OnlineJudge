Chia `n` viên kẹo giống nhau cho `k` bạn nhỏ. Bạn thứ `i` được nhận nhiều nhất `c_i` viên, cũng có
thể không nhận viên nào. Có bao nhiêu cách chia hết số kẹo?

### Dữ liệu vào
Dòng đầu gồm `n` và `k` (0 ≤ n ≤ 10^9, 1 ≤ k ≤ 16). Dòng thứ hai gồm `k` giới hạn `c_i` từ 0 đến
10^9.

### Kết quả
Số cách theo modulo 1000000007.

> Nếu không có giới hạn thì dễ. Hãy chọn một tập các bạn vượt giới hạn: đưa trước cho mỗi bạn đó
> `c_i + 1` viên rồi chia phần còn lại tự do. Cộng hoặc trừ tuỳ theo số bạn trong tập.
