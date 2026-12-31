Hãy tìm đường đi ngắn nhất từ thị trấn 1 đến thị trấn `n` và in ra. Nếu có nhiều đường ngắn nhất,
chọn đường có ít con đường nhất; nếu vẫn còn nhiều, lấy đường đứng đầu theo thứ tự từ điển (so sánh
thị trấn khác nhau đầu tiên).

### Dữ liệu vào
Dòng đầu gồm `n` và `m` (2 ≤ n ≤ 1000, 0 ≤ m ≤ 10^4). Mỗi dòng trong `m` dòng tiếp theo gồm `a`, `b`
và độ dài `w` (1 ≤ w ≤ 10^6) của một con đường đi được cả hai chiều.

### Kết quả
Dòng đầu là độ dài đường đi, dòng thứ hai là các thị trấn trên đường. In `-1` nếu không có đường đi.

> Hãy tính khoảng cách từ thị trấn `n` thay vì từ thị trấn 1. Sau đó đi từ thị trấn 1, luôn đến thị
> trấn lân cận nhỏ nhất vẫn nằm trên một đường tốt nhất.
