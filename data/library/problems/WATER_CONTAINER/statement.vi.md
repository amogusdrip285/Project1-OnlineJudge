Có `n` bức tường xếp thành một hàng, cách đều nhau một mét. Hai bức tường ở vị trí `i < j` giữ được
`(j - i) · min(h[i], h[j])` lít nước ở giữa; các bức tường nằm giữa không ảnh hưởng. Cặp tường tốt nhất giữ
được bao nhiêu nước?

### Dữ liệu vào
Dòng đầu gồm `n` (2 ≤ n ≤ 10^5). Dòng thứ hai gồm độ cao các bức tường, từ 0 đến 10^9.

### Kết quả
Lượng nước lớn nhất.

> Bắt đầu với hai bức tường ngoài cùng. Bức thấp hơn không thể thuộc một cặp tốt hơn nữa, nên có thể bỏ nó đi.
