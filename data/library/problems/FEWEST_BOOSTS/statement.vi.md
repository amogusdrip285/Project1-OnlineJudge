Một trò chơi có `n` màn liên tiếp. Màn `i` mất `t_i` giây, hoặc `s_i` giây nếu dùng một lượt tăng
tốc. Bạn phải qua mọi màn trong `T` giây. Cần ít nhất bao nhiêu lượt tăng tốc? Lượt tăng tốc chỉ
được mở dần: sau màn `i`, tổng số lượt đã dùng không được vượt quá `i / 2` (làm tròn lên).

### Dữ liệu vào
Dòng đầu gồm `n` và `T` (1 ≤ n ≤ 2000, 1 ≤ T ≤ 10^15). Mỗi dòng trong `n` dòng tiếp theo gồm `t_i`
và `s_i` (1 ≤ s_i ≤ t_i ≤ 10^12).

### Kết quả
Số lượt tăng tốc ít nhất, hoặc `-1` nếu không thể.

> Thời gian quá lớn để làm chỉ số. Với mỗi số lượt tăng tốc, hãy lưu thời gian nhỏ nhất.
