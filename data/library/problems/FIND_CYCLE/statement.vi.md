Có `n` thành phố được nối bởi các con đường hai chiều. Một chuyến đi vòng bắt đầu và kết thúc ở cùng một
thành phố, mỗi con đường đi qua nhiều nhất một lần. Có chuyến đi vòng nào gồm ít nhất một con đường không?

### Dữ liệu vào
Dòng đầu gồm `n` và `m` (1 ≤ n ≤ 10^5, 0 ≤ m ≤ 10^5). Mỗi dòng trong `m` dòng tiếp theo là một con đường
giữa hai thành phố khác nhau. Giữa hai thành phố có nhiều nhất một con đường. Các thành phố không nhất thiết
liên thông.

### Kết quả
`YES` nếu có, `NO` nếu không.

> Hãy tìm kiếm từ mỗi thành phố chưa thăm. Một con đường đến thành phố đã thăm, khác thành phố bạn vừa rời đi,
> sẽ khép kín một chu trình.
