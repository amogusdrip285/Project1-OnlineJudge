Bạn đi qua thành phố từ ô trên cùng bên trái đến ô dưới cùng bên phải, đi lên, xuống, trái hoặc
phải. Ở một số ô `T` có kẻ trộm. Độ an toàn của một đường đi là khoảng cách nhỏ nhất giữa một ô bất
kỳ trên đường và một kẻ trộm bất kỳ, trong đó khoảng cách là hiệu số hàng cộng với hiệu số cột.
Đường đi an toàn nhất có độ an toàn bao nhiêu?

### Dữ liệu vào
Dòng đầu gồm `n` và `m` (1 ≤ n, m ≤ 400). Tiếp theo là `n` dòng, mỗi dòng `m` ký tự: `.` hoặc `T`.
Có ít nhất một kẻ trộm. Bạn cũng có thể đi qua ô có kẻ trộm.

### Kết quả
Độ an toàn lớn nhất có thể.

> Trước hết tìm khoảng cách đến kẻ trộm gần nhất của mọi ô, bắt đầu từ mọi kẻ trộm cùng lúc. Sau đó
> tìm giới hạn tốt nhất.
