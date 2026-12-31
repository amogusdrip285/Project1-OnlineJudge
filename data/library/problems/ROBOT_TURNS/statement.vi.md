Một robot đi trong nhà kho từ `S` đến `E`. Đi thẳng thì dễ, nhưng mỗi lần đổi hướng (trái, phải hoặc
quay lại) đều tốn thời gian. Số lần đổi hướng ít nhất là bao nhiêu? Robot có thể bắt đầu theo hướng
bất kỳ. Nó không đi qua được các kệ hàng `#`.

### Dữ liệu vào
Dòng đầu gồm `n` và `m` (1 ≤ n, m ≤ 300, `n · m` ≥ 2). Tiếp theo là `n` dòng, mỗi dòng `m` ký tự:
`.`, `#`, một `S` và một `E`.

### Kết quả
Số lần đổi hướng ít nhất, hoặc `-1` nếu robot không thể đến `E`.

> Trạng thái là một vị trí cùng với một hướng. Đi thẳng tốn 0, đổi hướng tốn 1.
