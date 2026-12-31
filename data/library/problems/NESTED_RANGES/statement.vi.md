Với mỗi đoạn trong `n` đoạn trên một đường thẳng, hãy đếm xem nó chứa bao nhiêu đoạn khác, và bao
nhiêu đoạn khác chứa nó. Đoạn `[a, b]` chứa `[c, d]` nếu `a ≤ c` và `d ≤ b`. Các đoạn đều khác nhau.

### Dữ liệu vào
Dòng đầu gồm `n` (1 ≤ n ≤ 10^5). Mỗi dòng trong `n` dòng tiếp theo gồm hai đầu `a` và `b` của một
đoạn (1 ≤ a < b ≤ 10^9).

### Kết quả
Dòng đầu cho biết mỗi đoạn chứa bao nhiêu đoạn khác. Dòng thứ hai cho biết mỗi đoạn được bao nhiêu
đoạn khác chứa.

> Hãy sắp xếp theo đầu trái, đoạn dài hơn đứng trước. Khi đó một đoạn chỉ có thể chứa các đoạn đứng
> sau, nên chỉ cần so sánh đầu phải.
