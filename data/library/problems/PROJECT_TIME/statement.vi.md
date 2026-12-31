Một dự án có `n` công việc. Công việc `i` mất `t[i]` ngày và chỉ có thể bắt đầu khi mọi công việc mà nó phụ
thuộc đã xong. Bao nhiêu công việc cũng có thể làm cùng lúc. Dự án mất ít nhất bao nhiêu ngày?

### Dữ liệu vào
Dòng đầu gồm `n` và `m` (1 ≤ n ≤ 10^5, 0 ≤ m ≤ 10^5). Dòng thứ hai gồm thời gian của các công việc, từ 1 đến
10^9. Mỗi dòng trong `m` dòng tiếp theo gồm `a` và `b`: công việc `b` chỉ bắt đầu được sau khi xong công
việc `a`.

### Kết quả
Số ngày ít nhất, hoặc `-1` nếu các công việc phụ thuộc nhau theo vòng tròn.
