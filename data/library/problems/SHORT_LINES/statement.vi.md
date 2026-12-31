Hãy xử lý `n` lệnh trong một hệ toạ độ: `1 l r k b` vẽ đoạn của đường thẳng `y = k · x + b` từ
`x = l` đến `x = r`; `2 x` hỏi giá trị `y` lớn nhất trong mọi đoạn đã vẽ tại vị trí `x`.

### Dữ liệu vào
Dòng đầu gồm `n` (1 ≤ n ≤ 10^5). Mỗi dòng trong `n` dòng tiếp theo là một lệnh. Mọi `l`, `r` và `x`
đều từ 0 đến 10^5 (l ≤ r), mọi `k` từ -10^6 đến 10^6, và mọi `b` từ -10^12 đến 10^12. Có ít nhất một
câu hỏi.

### Kết quả
Với mỗi câu hỏi, in giá trị `y` lớn nhất trên một dòng, hoặc `NONE` nếu không đoạn nào phủ vị trí
này.

> Cây Li Chao giữ một đường thẳng ở mỗi nút: đường thắng ở điểm giữa. Đường thua chỉ có thể thắng ở
> một trong hai nửa. Một đoạn ngắn trước hết được chia vào vài nút, như trong cây phân đoạn thông
> thường.
