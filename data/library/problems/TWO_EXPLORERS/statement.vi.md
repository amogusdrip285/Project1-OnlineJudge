`m` con đường giữa `n` địa điểm lần lượt được mở. Với mỗi câu hỏi `x y z`: hai người bạn xuất phát
từ `x` và `y`, muốn cùng nhau thăm ít nhất `z` địa điểm khác nhau, tính cả nơi xuất phát. Sau khi mở
bao nhiêu con đường thì điều này lần đầu tiên có thể thực hiện?

### Dữ liệu vào
Dòng đầu gồm `n` và `m` (3 ≤ n ≤ 5 · 10^4, 2 ≤ m ≤ 5 · 10^4). Mỗi dòng trong `m` dòng tiếp theo là
một con đường nối hai địa điểm, theo thứ tự được mở. Khi mọi con đường đã mở thì đến được mọi nơi.
Dòng tiếp theo gồm `q` (1 ≤ q ≤ 5 · 10^4). Mỗi dòng trong `q` dòng tiếp theo gồm `x`, `y` và `z` (x
≠ y, 3 ≤ z ≤ n).

### Kết quả
Với mỗi câu hỏi, in số con đường trên một dòng.

> Với số con đường cố định, hãy xét nhóm của `x` và của `y`: cộng kích thước của chúng, hoặc chỉ lấy
> một nếu là cùng một nhóm. Chạy mọi phép tìm kiếm nhị phân cùng lúc với cấu trúc tập hợp rời nhau.
