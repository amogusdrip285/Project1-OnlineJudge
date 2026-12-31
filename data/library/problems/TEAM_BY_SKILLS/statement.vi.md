Một dự án cần `k` kỹ năng. Mỗi người trong `n` người có một số kỹ năng và yêu cầu một mức lương. Đội
rẻ nhất có đủ mọi kỹ năng tốn bao nhiêu?

### Dữ liệu vào
Dòng đầu gồm `n` và `k` (1 ≤ n ≤ 100, 1 ≤ k ≤ 12). Mỗi dòng trong `n` dòng tiếp theo gồm mức lương
(từ 1 đến 10^9) và một từ gồm `k` chữ số: chữ số thứ `i` là `1` nếu người đó có kỹ năng `i`.

### Kết quả
Tổng lương nhỏ nhất, hoặc `-1` nếu không đội nào có đủ kỹ năng.

> `cost[set]` là cách rẻ nhất để có ít nhất các kỹ năng trong `set`. Mỗi người cải thiện một số giá
> trị trong đó.
