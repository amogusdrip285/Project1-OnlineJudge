Một bàn cờ có các ô từ 1 đến `n`. Bạn bắt đầu ở ô 1 và tung xúc xắc: đi tới từ 1 đến 6 ô, nhưng
không bao giờ vượt quá `n`. Nếu dừng ở đầu của một cái thang hoặc một con rắn, bạn phải đi ngay đến
cuối của nó. Cần tung ít nhất bao nhiêu lần để đến ô `n`?

### Dữ liệu vào
Dòng đầu gồm `n` và `k` (2 ≤ n ≤ 10^5, 0 ≤ k < n / 2). Mỗi dòng trong `k` dòng tiếp theo gồm ô đầu
và ô cuối của một cái thang hoặc một con rắn. Không ô nào thuộc về hai thang hoặc rắn, và cả 1 lẫn
`n` đều không phải ô đầu.

### Kết quả
Số lần tung ít nhất, hoặc `-1` nếu không thể đến ô `n`.

> Mỗi ô là một điểm, mỗi lần tung là một bước. Tìm kiếm theo chiều rộng cho số bước ít nhất.
