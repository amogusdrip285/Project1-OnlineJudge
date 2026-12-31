Các con đường một chiều có độ dài nối `n` thành phố. Đường đi ngắn nhất từ thành phố 1 đến thành phố `n` dài
bao nhiêu, và có bao nhiêu đường đi khác nhau có độ dài đó?

### Dữ liệu vào
Dòng đầu gồm `n` và `m` (2 ≤ n ≤ 10^5, 1 ≤ m ≤ 10^5). Mỗi dòng trong `m` dòng tiếp theo gồm `a`, `b` và `w`:
đường một chiều từ `a` đến `b` dài `w` (1 ≤ w ≤ 10^9). Có thể có nhiều con đường giữa hai thành phố, chúng
tạo ra các đường đi khác nhau.

### Kết quả
Độ dài ngắn nhất và số đường đi theo modulo 10^9 + 7, hoặc `-1` nếu không có đường đi.

> Hãy mở rộng thuật toán Dijkstra: cùng với mỗi khoảng cách, lưu số cách đạt được khoảng cách đó.
