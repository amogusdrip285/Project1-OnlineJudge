Tính `a · b` theo modulo `m`. Các số lớn đến mức tích không vừa trong 64 bit.

### Dữ liệu vào
Dòng đầu gồm `t` (1 ≤ t ≤ 10^4). Mỗi dòng trong `t` dòng tiếp theo gồm `a`, `b` và `m` (0 ≤ a, b ≤
10^18, 1 ≤ m ≤ 10^18).

### Kết quả
Với mỗi dòng, in số dư trên một dòng.

> Làm giống như luỹ thừa nhanh, nhưng nhân đôi thay cho bình phương: `a · b` bằng hai lần
> `a · (b / 2)`, cộng thêm `a` nếu `b` lẻ.
