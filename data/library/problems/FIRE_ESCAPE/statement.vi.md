Một ngôi nhà có tường (`#`), ô trống (`.`), ô đang cháy (`F`) và bạn (`A`). Mỗi phút, bạn đi sang một ô
trống kề cạnh, sau đó lửa lan sang mọi ô kề cạnh không phải tường. Bạn không bao giờ được ở trong ô cháy, kể
cả ngay sau khi lửa vừa lan. Bạn an toàn ngay khi bước ra khỏi nhà từ một ô ở biên. Bạn có thể thoát ra
nhanh nhất trong bao lâu?

### Dữ liệu vào
Dòng đầu gồm `n` và `m` (1 ≤ n, m ≤ 1000). Mỗi dòng trong `n` dòng tiếp theo gồm `m` ký tự, có đúng một `A`.

### Kết quả
Số phút ít nhất, tính cả bước cuối cùng ra khỏi nhà, hoặc `-1` nếu không thể thoát.

> Trước hết hãy tính lửa đến từng ô vào lúc nào, bắt đầu đồng thời từ mọi ô đang cháy.
