Mọi nút của một cây có gốc 1 đều màu trắng. Hãy xử lý `q` lệnh: `1 x` đổi màu nút `x` từ trắng sang
đen hoặc ngược lại; `2 x` hỏi nút đen đầu tiên trên đường từ gốc đến `x`, tính cả hai đầu.

### Dữ liệu vào
Dòng đầu gồm `n` và `q` (1 ≤ n, q ≤ 10^5). Mỗi dòng trong `n - 1` dòng tiếp theo gồm hai nút được
nối với nhau. Mỗi dòng trong `q` dòng tiếp theo là một lệnh. Có ít nhất một câu hỏi.

### Kết quả
Với mỗi câu hỏi, in số của nút trên một dòng, hoặc `-1` nếu trên đường không có nút đen.

> Hãy chia cây thành các chuỗi nặng và giữ các nút đen của mỗi chuỗi trong một tập. Đường lên gốc chỉ
> đi qua ít chuỗi; đáp án nằm ở chuỗi cao nhất có nút đen trên đường.
