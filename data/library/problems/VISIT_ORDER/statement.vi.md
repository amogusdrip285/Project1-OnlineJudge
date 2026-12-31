Một lâu đài là một cây các căn phòng có lối vào ở phòng 1. Người hướng dẫn vào một phòng, rồi lần
lượt thăm mọi phòng bên dưới nó, luôn chọn phòng có số nhỏ nhất trước, rồi quay lại. Trả lời `q` câu
hỏi: nếu chuyến tham quan bắt đầu ở phòng `x` và chỉ đi trong phần bên dưới nó thì phòng mới thứ `k`
được vào là phòng nào?

### Dữ liệu vào
Dòng đầu gồm `n` và `q` (1 ≤ n, q ≤ 10^5). Dòng thứ hai gồm nút cha của các phòng từ 2 đến `n`. Mỗi
dòng trong `q` dòng tiếp theo gồm `x` và `k` (1 ≤ x, k ≤ n).

### Kết quả
Mỗi câu hỏi một dòng: số phòng, hoặc `-1` nếu chuyến tham quan có ít hơn `k` phòng. Phòng `x` là
phòng đầu tiên.

> Hãy ghi lại thứ tự của cả chuyến tham quan một lần. Chuyến đi từ `x` là một khối của danh sách này,
> bắt đầu tại `x`.
