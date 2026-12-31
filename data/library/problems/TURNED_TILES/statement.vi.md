Một viên gạch vuông được chia thành `n` × `n` ô nhỏ, mỗi ô được sơn một trong `c` màu. Hai viên gạch
là như nhau nếu có thể xoay một viên để nó giống viên kia. Có bao nhiêu viên gạch khác nhau?

### Dữ liệu vào
Một dòng gồm `n` và `c` (1 ≤ n ≤ 10^9, 1 ≤ c ≤ 10^9).

### Kết quả
Số viên gạch khác nhau theo modulo 1000000007.

> Bổ đề Burnside: với mỗi phép xoay trong bốn phép, hãy đếm số cách sơn không bị nó thay đổi, rồi lấy
> trung bình.
