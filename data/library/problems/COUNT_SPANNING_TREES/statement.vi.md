Có thể xây `m` con đường giữa `n` thị trấn. Có bao nhiêu cách chọn đúng `n - 1` con đường sao cho
mọi thị trấn được nối với nhau?

### Dữ liệu vào
Dòng đầu gồm `n` và `m` (1 ≤ n ≤ 200, 0 ≤ m ≤ 10^4). Mỗi dòng trong `m` dòng tiếp theo là một con
đường có thể xây giữa hai thị trấn khác nhau. Nhiều con đường giữa cùng hai thị trấn được coi là
khác nhau.

### Kết quả
Số cách theo modulo 1000000007.

> Định lý Kirchhoff: viết số con đường của mỗi thị trấn trên đường chéo, và trừ số con đường giữa hai
> thị trấn vào các ô khác. Bỏ đi một hàng và một cột rồi tính định thức.
