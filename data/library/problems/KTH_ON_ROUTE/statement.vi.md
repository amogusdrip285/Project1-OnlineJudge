`n` ngôi làng được nối bởi `n - 1` con đường. Với `q` câu hỏi `a b k`: bạn đi từ `a` đến `b`. Ngôi
làng thứ `k` trên đường là làng nào? Làng `a` là làng thứ nhất.

### Dữ liệu vào
Dòng đầu gồm `n` và `q` (1 ≤ n, q ≤ 10^5). Mỗi dòng trong `n - 1` dòng tiếp theo là một con đường
nối hai làng. Mỗi dòng trong `q` dòng tiếp theo gồm `a`, `b` và `k` (1 ≤ k ≤ n).

### Kết quả
Mỗi câu hỏi một dòng: số của ngôi làng, hoặc `-1` nếu đường đi có ít hơn `k` làng.

> Đường đi lên đến tổ tiên chung thấp nhất rồi đi xuống. Một nơi trên đoạn đi xuống nằm phía trên `b`
> một số bước nhất định.
