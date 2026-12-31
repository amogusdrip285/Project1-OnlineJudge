Một hệ thống tàu điện ngầm có `n` nhà ga và `m` tuyến hai chiều giữa chúng, và hệ thống liên thông. Một nhà
ga là quan trọng nếu việc đóng cửa nó làm một số nhà ga khác bị tách rời nhau. Những nhà ga nào quan trọng?

### Dữ liệu vào
Dòng đầu gồm `n` và `m` (2 ≤ n ≤ 10^5, 1 ≤ m ≤ 10^5). Mỗi dòng trong `m` dòng tiếp theo là một tuyến nối hai
nhà ga khác nhau.

### Kết quả
Dòng đầu là số nhà ga quan trọng. Dòng thứ hai liệt kê chúng theo thứ tự tăng dần (để trống nếu không có).

> Đây là các đỉnh khớp. Khi tìm kiếm theo chiều sâu, hãy so sánh thời điểm tìm thấy một nhà ga với nhà ga sớm
> nhất mà phần bên dưới một nút con có thể tới được.
