Một con đường là trọng yếu cho chuyến đi từ `a` đến `b` nếu mọi hành trình từ `a` đến `b` đều phải
dùng nó. Với `q` chuyến đi: có bao nhiêu con đường trọng yếu?

### Dữ liệu vào
Dòng đầu gồm `n`, `m` và `q` (2 ≤ n ≤ 10^5, 1 ≤ m, q ≤ 10^5). Mỗi dòng trong `m` dòng tiếp theo là
một con đường nối hai thị trấn khác nhau. Mạng lưới liên thông. Mỗi dòng trong `q` dòng tiếp theo là
một chuyến đi `a b`.

### Kết quả
Với mỗi chuyến đi, in số con đường trọng yếu trên một dòng.

> Chỉ có cầu mới có thể là trọng yếu. Trong cây DFS, hãy đếm số cầu từ gốc đến mỗi thị trấn và dùng tổ
> tiên chung thấp nhất.
