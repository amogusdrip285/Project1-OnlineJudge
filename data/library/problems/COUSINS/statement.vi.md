Trong một gia đình, mỗi người trừ người số 1 có một cha hoặc mẹ được ghi. Tổ tiên thứ `k` của một người là
cha mẹ (k = 1), ông bà (k = 2), và cứ thế tiếp tục. Với mỗi câu hỏi `x k`: có bao nhiêu người khác có cùng
tổ tiên thứ `k` với `x`?

### Dữ liệu vào
Dòng đầu gồm `n` và `q` (2 ≤ n ≤ 10^5, 1 ≤ q ≤ 10^5). Dòng thứ hai gồm `n - 1` số: cha hoặc mẹ của người 2,
3, …, n. Mỗi dòng trong `q` dòng tiếp theo gồm `x` và `k` (1 ≤ x, k ≤ n).

### Kết quả
Với mỗi câu hỏi, in đáp án trên một dòng. Nếu `x` không có tổ tiên thứ `k`, đáp án là 0.

> Trước hết hãy tìm tổ tiên. Sau đó đếm những người bên dưới có cùng độ sâu với `x`: theo thứ tự duyệt chiều
> sâu, họ đứng liền nhau trong số những người ở độ sâu đó.
