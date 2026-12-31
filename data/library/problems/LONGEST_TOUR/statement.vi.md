Một thị trấn có `n` điểm tham quan. Các lối đi một chiều luôn dẫn từ một điểm đến điểm có số lớn hơn, mỗi
lối đi mất một số phút. Bạn bắt đầu ở điểm 1 và phải có mặt ở điểm `n` sau nhiều nhất `T` phút. Bạn có thể
thăm nhiều nhất bao nhiêu điểm, tính cả điểm đầu và điểm cuối?

### Dữ liệu vào
Dòng đầu gồm `n`, `m` và `T` (2 ≤ n ≤ 1000, 1 ≤ m ≤ 5000, 1 ≤ T ≤ 10^9). Mỗi dòng trong `m` dòng tiếp theo
gồm `a`, `b` và `t`: lối đi từ `a` đến `b` mất `t` phút (a < b, 1 ≤ t ≤ 10^9).

### Kết quả
Số điểm tham quan nhiều nhất, hoặc `0` nếu không thể đến điểm `n` kịp giờ.

> `T` quá lớn để lập bảng. Hãy lưu thời gian nhỏ nhất cho mỗi điểm và mỗi số lượng điểm đã thăm.
