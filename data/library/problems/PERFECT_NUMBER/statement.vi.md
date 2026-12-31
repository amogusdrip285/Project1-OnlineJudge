Cộng mọi ước của `n`, trừ chính `n`. Nếu tổng bằng `n` thì đó là số hoàn hảo, ví dụ 6 = 1 + 2 + 3.
Nếu tổng nhỏ hơn, `n` là số thiếu; nếu lớn hơn, `n` là số dư thừa.

### Dữ liệu vào
Một số nguyên `n` (1 ≤ n ≤ 10^12).

### Kết quả
`PERFECT` (hoàn hảo), `POOR` (thiếu) hoặc `RICH` (dư thừa).

> Các ước đi thành cặp: cùng với `d` ta có `n / d`. Vì vậy chỉ cần thử `d` đến √n.
