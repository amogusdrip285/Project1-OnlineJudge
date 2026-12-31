Hai người chơi lần lượt cắt một cái cây có gốc 1. Mỗi người chọn một cạnh và cắt nó; phần không còn
nối với gốc sẽ rơi xuống và ra khỏi trò chơi. Ai không cắt được nữa thì thua. Nếu cả hai chơi tối ưu
thì ai thắng?

### Dữ liệu vào
Dòng đầu gồm `n` (1 ≤ n ≤ 10^5). Dòng thứ hai gồm nút cha của các nút từ 2 đến `n`.

### Kết quả
`FIRST` hoặc `SECOND`. Nếu là `FIRST`, in thêm trên dòng thứ hai số nhát cắt đầu tiên khác nhau dẫn
đến chiến thắng.

> Giá trị của một nút là XOR của `value + 1` trên mọi nút con. Để đếm các nhát cắt thắng, hãy đi từ
> gốc xuống và hỏi mỗi phần cần có giá trị nào để tổng trở thành 0.
