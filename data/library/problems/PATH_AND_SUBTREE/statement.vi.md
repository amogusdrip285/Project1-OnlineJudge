Mỗi thị trấn trong một cây có gốc 1 lúc đầu có 0 đồng xu. Hãy xử lý `q` lệnh: `1 a b v` cho mỗi thị
trấn trên đường từ `a` đến `b` thêm `v` đồng xu; `2 x` hỏi tổng số xu trong vùng bên dưới `x`, tính
cả `x`.

### Dữ liệu vào
Dòng đầu gồm `n` và `q` (1 ≤ n, q ≤ 5 · 10^4). Mỗi dòng trong `n - 1` dòng tiếp theo gồm hai thị
trấn được nối với nhau. Mỗi dòng trong `q` dòng tiếp theo là một lệnh (1 ≤ v ≤ 10^6). Có ít nhất một
câu hỏi.

### Kết quả
Với mỗi câu hỏi, in đáp án trên một dòng.

> Trong thứ tự nặng-nhẹ, mỗi cây con cũng là một đoạn nếu luôn thăm nút con nặng trước. Vì vậy bạn cần
> một cấu trúc cộng đoạn và tính tổng đoạn. Cũng có một cách ngắn hơn dùng mảng hiệu trên cây.
