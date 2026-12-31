Một bảng có `n` hàng và `m` cột bóng đèn, mỗi bóng cũng là một nút bấm. Bấm một bóng đèn sẽ đổi
trạng thái của nó và các bóng bên trên, bên dưới, bên trái và bên phải. Có bao nhiêu cách chọn một
tập các bóng đèn để bấm sao cho mọi đèn đều tắt?

### Dữ liệu vào
Dòng đầu gồm `n` và `m` (1 ≤ n, m ≤ 20). Mỗi dòng trong `n` dòng tiếp theo gồm `m` chữ số: `1` là
đèn đang sáng, `0` là đèn đang tắt.

### Kết quả
Số tập như vậy theo modulo 1000000007 (0 nếu không thể).

> Mỗi bóng đèn cho một phương trình theo modulo 2. Hãy giải hệ bằng phép khử Gauss, coi mỗi hàng là
> một tập bit. Mỗi biến tự do làm số nghiệm tăng gấp đôi.
