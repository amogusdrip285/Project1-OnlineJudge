Một chiếc vòng tay có `n` hạt, mỗi hạt có một trong `c` màu. Có thể xoay vòng quanh cổ tay và cũng
có thể lật ngược vòng; nó vẫn là cùng một chiếc vòng. Có bao nhiêu chiếc vòng khác nhau?

### Dữ liệu vào
Dòng đầu gồm `t` (1 ≤ t ≤ 100). Mỗi dòng trong `t` dòng tiếp theo gồm `n` và `c` (1 ≤ n ≤ 10^6, 1 ≤
c ≤ 10^9).

### Kết quả
Với mỗi câu hỏi, in số chiếc vòng theo modulo 1000000007 trên một dòng.

> Với phép xoay, xoay đi `i` hạt giữ nguyên `c^gcd(i, n)` mẫu. Với phép lật, hãy nhìn trục đối xứng:
> nó đi qua các hạt hoặc đi giữa các hạt. Cuối cùng chia cho `2n`.
