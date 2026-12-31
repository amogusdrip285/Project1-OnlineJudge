`n` ngôi làng được nối bởi `n - 1` con đường, nên giữa hai làng có đúng một hành trình. Mỗi con đường có một
độ dốc. Với mỗi câu hỏi `a b`, con đường dốc nhất trên hành trình từ `a` đến `b` dốc bao nhiêu?

### Dữ liệu vào
Dòng đầu gồm `n` và `q` (2 ≤ n ≤ 10^5, 1 ≤ q ≤ 10^5). Mỗi dòng trong `n - 1` dòng tiếp theo là một con
đường: hai ngôi làng và độ dốc (1 đến 10^9). Mỗi dòng trong `q` dòng tiếp theo gồm hai làng khác nhau `a` và
`b`.

### Kết quả
Với mỗi câu hỏi, in đáp án trên một dòng.

> Hãy nâng cả hai làng lên tổ tiên chung thấp nhất của chúng. Với mỗi bước nhảy qua 2^k con đường, lưu thêm độ
> dốc lớn nhất trên đó.
