Nhân hai đa thức.

### Dữ liệu vào
Dòng đầu gồm `n` và `m` (0 ≤ n, m ≤ 50000): bậc của `A` và `B`. Dòng thứ hai gồm `n + 1` hệ số của
`A` và dòng thứ ba gồm `m + 1` hệ số của `B`, bắt đầu từ hệ số tự do. Các hệ số là số nguyên từ 0
đến 998244352.

### Kết quả
`n + m + 1` hệ số của `A · B` trên một dòng, lấy số dư khi chia cho 998244353, bắt đầu từ hệ số tự
do.

> Tính mọi tích cần 2.5·10^9 bước. Số chia được chọn để dùng được biến đổi số học (NTT):
> `998244353 = 119·2^23 + 1`, và 3 là một căn nguyên thuỷ.
