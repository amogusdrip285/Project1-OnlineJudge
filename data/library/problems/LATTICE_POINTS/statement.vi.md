Các góc của một khu đất là những điểm có toạ độ nguyên; đường biên không tự cắt. Tại mỗi điểm có toạ
độ nguyên có một cái cây. Có bao nhiêu cây nằm bên trong khu đất, và bao nhiêu cây nằm đúng trên
đường biên?

### Dữ liệu vào
Dòng đầu gồm `n` (3 ≤ n ≤ 10^5). Mỗi dòng trong `n` dòng tiếp theo gồm toạ độ của một góc, theo thứ
tự quanh khu đất. Mọi toạ độ đều từ -10^9 đến 10^9.

### Kết quả
Số cây bên trong và số cây trên đường biên.

> Trên cạnh từ `P` đến `Q` có `gcd(|dx|, |dy|)` bước giữa các cây. Định lý Pick liên hệ diện tích với
> hai số này: `A = i + b/2 - 1`.
