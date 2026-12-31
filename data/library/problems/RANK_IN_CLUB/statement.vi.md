`n` kỳ thủ có sức cờ khác nhau. Lúc đầu mỗi người ở một câu lạc bộ riêng. Hãy xử lý `q` lệnh:
`1 a b` gộp câu lạc bộ của `a` và của `b` (không có gì xảy ra nếu cùng câu lạc bộ); `2 a k` hỏi kỳ
thủ có sức cờ lớn thứ `k` trong câu lạc bộ của `a`.

### Dữ liệu vào
Dòng đầu gồm `n` và `q` (1 ≤ n, q ≤ 10^5). Dòng thứ hai gồm sức cờ: các số từ 1 đến `n` theo thứ tự
bất kỳ. Mỗi dòng trong `q` dòng tiếp theo là một lệnh (1 ≤ a, b ≤ n, 1 ≤ k ≤ 10). Có ít nhất một câu
hỏi.

### Kết quả
Với mỗi câu hỏi, in số của kỳ thủ, hoặc `-1` nếu câu lạc bộ có ít hơn `k` thành viên.

> Hãy giữ thành viên của mỗi câu lạc bộ trong một tập đã sắp xếp. Khi gộp hai câu lạc bộ, chuyển thành
> viên của câu lạc bộ nhỏ hơn.
