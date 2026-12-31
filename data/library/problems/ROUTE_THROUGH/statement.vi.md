`n` ngôi làng được nối bởi `n - 1` con đường. Với `q` câu hỏi `a b c`: đường đi từ `a` đến `b` có
qua làng `c` không? Nếu không, `c` cách đường đi đó bao xa?

### Dữ liệu vào
Dòng đầu gồm `n` và `q` (1 ≤ n, q ≤ 10^5). Mỗi dòng trong `n - 1` dòng tiếp theo là một con đường
nối hai làng. Mỗi dòng trong `q` dòng tiếp theo gồm `a`, `b` và `c`.

### Kết quả
Mỗi câu hỏi một dòng: số con đường từ `c` đến làng gần nhất trên đường đi (0 nếu `c` nằm trên đó).

> Đi từ `a` đến `c` rồi đến `b` sẽ dùng đường đi chính một lần và đoạn rẽ vào `c` hai lần.
