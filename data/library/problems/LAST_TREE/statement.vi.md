Phải cưa `n` cái cây xuống sát đất. Mỗi giây, một chiếc cưa làm một cây ngắn đi 1 mét, rồi phải sạc
lại. Mỗi lần sạc tốn `b_i`, trong đó `i` là số lớn nhất của một cây đã bị cưa hết. Trước lần cưa đầu
tiên, cưa được sạc miễn phí. Độ cao tăng dần: `1 = a_1 < a_2 < …`, và giá sạc giảm dần:
`b_1 > b_2 > … > b_n = 0`. Tổng chi phí nhỏ nhất là bao nhiêu?

### Dữ liệu vào
Dòng đầu gồm `n` (1 ≤ n ≤ 10^5). Dòng thứ hai gồm các độ cao `a_i`, dòng thứ ba gồm các giá `b_i`.
Mọi số đều không quá 10^9.

### Kết quả
Tổng chi phí nhỏ nhất.

> Khi cây cuối cùng đã đổ thì mọi thứ còn lại đều miễn phí. Gọi `cost[i]` là giá để cưa hết cây `i`
> ngay sau cây `j`: `cost[j] + b_j · a_i`. Với mỗi `j`, đó là một đường thẳng theo `a_i`.
