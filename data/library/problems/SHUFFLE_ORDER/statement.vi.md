Một chiếc máy luôn xáo `n` lá bài theo cùng một cách: lá bài ở vị trí `i` chuyển đến vị trí `p[i]`. Sau bao
nhiêu lần xáo thì mọi lá bài trở về vị trí ban đầu?

### Dữ liệu vào
Dòng đầu gồm `n` (1 ≤ n ≤ 10^5). Dòng thứ hai gồm `p[1], …, p[n]`, một hoán vị của các số từ 1 đến `n`.

### Kết quả
Số lần xáo dương nhỏ nhất, theo modulo 10^9 + 7.

> Các lá bài di chuyển theo chu trình. Đáp án là bội chung nhỏ nhất của độ dài các chu trình; nó có thể rất
> lớn nên hãy làm việc với các thừa số nguyên tố.
