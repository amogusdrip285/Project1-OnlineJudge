Mỗi người trong công ty trừ nhân viên số 1 có một cấp trên trực tiếp. Một nhóm gồm một người cùng tất cả
những người bên dưới họ. Có hai loại sự kiện: `1 x v` thưởng `v` đồng xu cho mọi người trong nhóm của `x`,
và `2 x` hỏi `x` có bao nhiêu xu. Ban đầu mọi người có 0 xu.

### Dữ liệu vào
Dòng đầu gồm `n` và `q` (2 ≤ n ≤ 10^5, 1 ≤ q ≤ 10^5). Dòng thứ hai gồm `n - 1` số: cấp trên trực tiếp của
nhân viên 2, 3, …, n. Mỗi dòng trong `q` dòng tiếp theo là một sự kiện (1 ≤ v ≤ 10^9).

### Kết quả
Với mỗi sự kiện loại 2, in đáp án trên một dòng.

> Theo thứ tự duyệt chiều sâu, mỗi nhóm là một đoạn gồm những người liên tiếp. Cộng vào một đoạn và hỏi một vị
> trí rất dễ với cây Fenwick.
