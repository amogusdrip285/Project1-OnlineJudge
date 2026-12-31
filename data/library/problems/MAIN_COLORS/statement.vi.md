Mỗi nút của cây có gốc là nút 1 có một màu. Với mỗi nút, xét phần cây gồm nút đó và tất cả các nút bên dưới.
Hãy cộng số của mọi màu xuất hiện nhiều nhất trong phần này; nếu nhiều màu xuất hiện nhiều như nhau thì cộng
tất cả.

### Dữ liệu vào
Dòng đầu gồm `n` (1 ≤ n ≤ 10^5). Dòng thứ hai gồm màu của các nút, từ 1 đến `n`. Mỗi dòng trong `n - 1` dòng
tiếp theo là một cành nối hai nút.

### Kết quả
Một dòng gồm `n` tổng, cho các nút từ 1 đến `n`.

> Hãy lưu số lần xuất hiện của từng màu bằng một map cho mỗi phần. Khi gộp hai map, luôn đưa map nhỏ vào map
> lớn.
