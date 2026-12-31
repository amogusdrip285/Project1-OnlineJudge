Một chiếc máy luôn xáo `n` lá bài theo cùng một cách: lá bài ở vị trí `i` chuyển đến vị trí `p[i]`. Sau `k`
lần xáo, mỗi lá bài ở đâu?

### Dữ liệu vào
Dòng đầu gồm `n` và `k` (1 ≤ n ≤ 10^5, 0 ≤ k ≤ 10^18). Dòng thứ hai gồm `p[1], …, p[n]`, một hoán vị của các
số từ 1 đến `n`.

### Kết quả
`n` số: vị trí của các lá bài ban đầu ở vị trí 1, 2, …, n.

> Mỗi lá bài di chuyển theo một chu trình. Trong chu trình có độ dài `c`, chỉ `k mod c` là quan trọng.
