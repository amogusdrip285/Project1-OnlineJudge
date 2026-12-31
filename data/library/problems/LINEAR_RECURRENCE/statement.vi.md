Một dãy số bắt đầu bằng `a_1, …, a_k`. Mỗi số sau đó là
`a_i = c_1 · a_(i-1) + c_2 · a_(i-2) + … + c_k · a_(i-k)`. Hãy tìm `a_n`.

### Dữ liệu vào
Dòng đầu gồm `k` và `n` (1 ≤ k ≤ 40, 1 ≤ n ≤ 10^18). Dòng thứ hai gồm `a_1` đến `a_k`, dòng thứ ba
gồm `c_1` đến `c_k`. Tất cả các số này đều từ 0 đến 10^9.

### Kết quả
Số `a_n` theo modulo 1000000007.

> Hãy viết `k` số cuối thành một cột. Mỗi bước là một phép nhân với một ma trận cố định.
