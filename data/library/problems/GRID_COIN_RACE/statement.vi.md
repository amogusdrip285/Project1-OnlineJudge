Một robot đứng ở ô trên cùng bên trái của một bảng số. Hai người chơi lần lượt di chuyển nó một ô
sang phải hoặc xuống dưới. Ai đưa nó vào một ô thì nhận số điểm ghi ở ô đó (có thể âm). Trò chơi kết
thúc ở ô dưới cùng bên phải. Nếu cả hai chơi tối ưu thì người thứ nhất hơn người thứ hai bao nhiêu
điểm?

### Dữ liệu vào
Dòng đầu gồm `n` và `m` (1 ≤ n, m ≤ 500). Mỗi dòng trong `n` dòng tiếp theo gồm `m` số nguyên từ
-10^6 đến 10^6. Số ở ô đầu tiên không được tính.

### Kết quả
Điểm của người thứ nhất trừ điểm của người thứ hai.

> Hãy nghĩ ngược lại: `lead[y][x]` là số điểm hơn mà người đang đến lượt có thể đạt được tính từ ô
> này.
