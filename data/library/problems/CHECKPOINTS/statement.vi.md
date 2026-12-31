Một thành phố có `n` ngã tư với các con đường một chiều. Xe cảnh sát ở ngã tư `i` cũng bảo vệ được
ngã tư `j` nếu nó có thể chạy từ `i` đến `j` rồi quay lại. Một chốt ở ngã tư `i` tốn `c_i`. Tốn ít
nhất bao nhiêu để bảo vệ cả thành phố, và có bao nhiêu cách chọn chốt với giá này mà dùng ít chốt
nhất?

### Dữ liệu vào
Dòng đầu gồm `n` và `m` (1 ≤ n ≤ 10^5, 0 ≤ m ≤ 10^5). Dòng thứ hai gồm các chi phí `c_i` từ 0 đến
10^9. Mỗi dòng trong `m` dòng tiếp theo là một con đường từ `a` đến `b`.

### Kết quả
Chi phí nhỏ nhất, và số cách theo modulo 1000000007.

> Mỗi nhóm liên thông mạnh cần đúng một chốt. Hãy lấy nơi rẻ nhất trong mỗi nhóm và đếm xem có bao
> nhiêu nơi có giá này.
