Hai số nguyên tố cùng nhau nếu ước chung duy nhất của chúng là 1. Có bao nhiêu số từ 1 đến `n`
nguyên tố cùng nhau với `n`? (Đây là hàm Euler φ.)

### Dữ liệu vào
Dòng đầu gồm `t` (1 ≤ t ≤ 100). Mỗi dòng trong `t` dòng tiếp theo gồm một số nguyên `n` (1 ≤ n ≤
10^9).

### Kết quả
Với mỗi số, in số lượng trên một dòng.

> Nếu `p` là ước nguyên tố của `n` thì cứ `p` số có đúng một số chia hết cho `p`. Vì vậy hãy nhân `n`
> với `(p - 1) / p` cho mỗi ước nguyên tố khác nhau.
