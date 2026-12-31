Chọn `k` trong `n` số theo mọi cách có thể rồi nhân chúng với nhau. Tổng của mọi tích này là bao
nhiêu?

### Dữ liệu vào
Dòng đầu gồm `n` và `k` (1 ≤ k ≤ n ≤ 5 · 10^4). Dòng thứ hai gồm `n` số nguyên từ 0 đến 10^9.

### Kết quả
Tổng theo modulo 998244353.

> Hãy xét `(1 + a_1 x)(1 + a_2 x) … (1 + a_n x)`: đáp án là hệ số của `x^k`. Hãy nhân các thừa số một
> cách cân bằng: trước hết là hai nửa, sau đó là tích của chúng bằng một phép biến đổi nhanh.
