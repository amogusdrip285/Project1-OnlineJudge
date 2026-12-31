Mỗi nút của một cây có gốc 1 có một bóng đèn. Hãy xử lý `q` lệnh: `1 x` đổi trạng thái mọi bóng đèn
bên dưới `x`, tính cả `x` (sáng thành tắt, tắt thành sáng); `2 x` hỏi bên dưới `x`, tính cả `x`, có
bao nhiêu đèn sáng.

### Dữ liệu vào
Dòng đầu gồm `n` và `q` (1 ≤ n, q ≤ 10^5). Dòng thứ hai gồm nút cha của các nút từ 2 đến `n`. Dòng
thứ ba gồm một từ có `n` chữ số: `1` nếu lúc đầu đèn của nút đang sáng, `0` nếu đang tắt. Mỗi dòng
trong `q` dòng tiếp theo là một lệnh. Có ít nhất một câu hỏi.

### Kết quả
Với mỗi câu hỏi, in đáp án trên một dòng.

> Đổi trạng thái một đoạn biến số đèn sáng `c` thành `size - c`. Cây phân đoạn với dấu "còn phải đổi"
> làm được việc này.
