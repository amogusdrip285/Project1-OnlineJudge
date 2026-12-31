Hãy chọn một đoạn gồm các số liền nhau trong một dãy. Giá trị của đoạn bằng 1 lần số đầu tiên cộng 2
lần số thứ hai cộng 3 lần số thứ ba, và cứ thế. Giá trị lớn nhất có thể là bao nhiêu? Đoạn có thể
rỗng; khi đó giá trị là 0.

### Dữ liệu vào
Dòng đầu gồm `n` (1 ≤ n ≤ 2 · 10^5). Dòng thứ hai gồm `n` số nguyên từ -10^7 đến 10^7.

### Kết quả
Giá trị lớn nhất.

> Với các tổng cộng dồn `P` của `a_i` và `Q` của `i · a_i`, đoạn sau `l` đến hết `r` có giá trị
> `Q_r - Q_l - l · (P_r - P_l)`. Với mỗi `l`, đó là một đường thẳng theo `P_r`.
