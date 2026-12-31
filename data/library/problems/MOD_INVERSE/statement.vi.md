Theo modulo số nguyên tố `p`, chia cho `b` nghĩa là nhân với số `x` thoả mãn `b · x ≡ 1`. Hãy tính
`a / b` theo modulo `p` cho `t` cặp số.

### Dữ liệu vào
Dòng đầu gồm `t` và số nguyên tố `p` (1 ≤ t ≤ 10^4, 2 ≤ p ≤ 10^9 + 7). Mỗi dòng trong `t` dòng tiếp
theo gồm `a` và `b` (0 ≤ a < p, 1 ≤ b < p).

### Kết quả
Với mỗi cặp, in kết quả từ 0 đến `p - 1` trên một dòng.

> Định lý nhỏ Fermat nói rằng `b^(p-1) ≡ 1`. Vì vậy `b^(p-2)` chính là số cần tìm.
