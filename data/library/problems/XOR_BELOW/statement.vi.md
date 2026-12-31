Có bao nhiêu cặp vị trí `i < j` trong một dãy thoả mãn `a_i XOR a_j < k`?

### Dữ liệu vào
Dòng đầu gồm `n` và `k` (1 ≤ n ≤ 10^5, 0 ≤ k ≤ 10^9). Dòng thứ hai gồm `n` số nguyên từ 0 đến 10^9.

### Kết quả
Số cặp.

> Hãy lưu các số bên trái trong một cây trie nhị phân kèm số đếm. Đi theo các bit của `a_j XOR k` từ
> trên xuống; mỗi khi bit của `k` bằng 1 thì cả một nhánh được tính.
