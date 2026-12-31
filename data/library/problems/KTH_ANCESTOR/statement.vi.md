Trong một công ty, mỗi người trừ nhân viên số 1 có một cấp trên trực tiếp. Cấp trên thứ 1 của một người là
cấp trên trực tiếp, cấp trên thứ 2 là cấp trên của người đó, và cứ thế tiếp tục. Hãy trả lời `q` câu hỏi: ai
là cấp trên thứ `k` của `x`?

### Dữ liệu vào
Dòng đầu gồm `n` và `q` (2 ≤ n ≤ 10^5, 1 ≤ q ≤ 10^5). Dòng thứ hai gồm `n - 1` số: cấp trên trực tiếp của
nhân viên 2, 3, …, n. Mỗi dòng trong `q` dòng tiếp theo gồm `x` và `k` (1 ≤ x, k ≤ n).

### Kết quả
Với mỗi câu hỏi, in số của cấp trên trên một dòng, hoặc `-1` nếu không có.

> Hãy chuẩn bị sẵn cấp trên thứ 1, 2, 4, 8, … của mọi người.
