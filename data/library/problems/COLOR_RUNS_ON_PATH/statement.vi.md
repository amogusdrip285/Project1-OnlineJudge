Mỗi ngôi nhà trong một ngôi làng hình cây có một màu. Hãy xử lý `q` lệnh: `1 x c` sơn nhà `x` bằng
màu `c`; `2 a b` hỏi trên đường từ `a` đến `b` bạn thấy bao nhiêu khối màu. Các nhà liền nhau cùng
màu thuộc về một khối.

### Dữ liệu vào
Dòng đầu gồm `n` và `q` (1 ≤ n, q ≤ 5 · 10^4). Dòng thứ hai gồm màu của các ngôi nhà. Mỗi dòng trong
`n - 1` dòng tiếp theo gồm hai nhà có đường nối nhau. Mỗi dòng trong `q` dòng tiếp theo là một lệnh.
Mọi màu đều từ 1 đến 10^9. Có ít nhất một câu hỏi.

### Kết quả
Với mỗi câu hỏi, in đáp án trên một dòng.

> Số khối bằng 1 cộng số lần đổi màu. Cho mỗi nút (trừ gốc) giá trị 1 nếu màu của nó khác nút cha.
> Nhưng một ngôi nhà được sơn lại có nhiều nút con: chỉ đếm sự thay đổi với nút con nặng trong cây,
> còn các cạnh nhẹ thì so sánh trực tiếp.
