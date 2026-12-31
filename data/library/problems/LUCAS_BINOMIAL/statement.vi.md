Có bao nhiêu cách chọn `k` trong `n` đồ vật? In số dư khi chia đáp án cho số nguyên tố `p`. Ở đây
`n` có thể lớn hơn `p` rất nhiều.

### Dữ liệu vào
Dòng đầu gồm số nguyên tố `p` (2 ≤ p ≤ 10^5) và số câu hỏi `t` (1 ≤ t ≤ 10^4). Mỗi dòng trong `t`
dòng tiếp theo gồm `n` và `k` (0 ≤ k ≤ n ≤ 10^18).

### Kết quả
Với mỗi câu hỏi, in số dư trên một dòng.

> `n!` chứa thừa số `p`, nên không thể chia cho giai thừa. Định lý Lucas: viết `n` và `k` trong hệ cơ
> số `p`, rồi nhân các kết quả của từng chữ số.
