Một hành tinh tròn được chia thành `m` khu vực, mỗi khu vực thuộc về một trong `n` nước. `k` trận
mưa sao băng lần lượt đến. Trận `l r a` mang `a` gam bụi sao đến mỗi khu vực từ `l` đến `r`; nếu
`l > r` thì nó đi qua các khu vực từ `l` đến `m` rồi từ 1 đến `r`. Nước `i` muốn thu được `p_i` gam
trên tất cả các khu vực của mình. Sau bao nhiêu trận mưa thì nước đó có đủ?

### Dữ liệu vào
Dòng đầu gồm `n`, `m` và `k` (1 ≤ n, m, k ≤ 5 · 10^4). Dòng thứ hai gồm chủ của các khu vực, dòng
thứ ba gồm các mong muốn `p_i` (1 ≤ p_i ≤ 10^9). Mỗi dòng trong `k` dòng tiếp theo gồm một trận mưa
`l r a` (1 ≤ l, r ≤ m, 1 ≤ a ≤ 10^9).

### Kết quả
`n` dòng: số trận mưa cho mỗi nước, hoặc `-1` nếu nước đó không bao giờ có đủ.

> Tìm kiếm nhị phân cho một nước phải phát lại các trận mưa nhiều lần. Hãy làm mọi phép tìm kiếm nhị
> phân cùng lúc: sắp xếp các nước theo điểm giữa và mỗi vòng chỉ phát lại các trận mưa một lần.
