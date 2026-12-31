Một dãy số đôi một khác nhau được sắp xếp từ nhỏ đến lớn. Sau đó dãy bị cắt thành hai phần và hai phần đổi
chỗ cho nhau, chẳng hạn `1 2 4 6 9` có thể thành `6 9 1 2 4`. Với mỗi câu hỏi `x`, hãy tìm vị trí của `x`.

### Dữ liệu vào
Dòng đầu gồm `n` và `q` (1 ≤ n, q ≤ 10^5). Dòng thứ hai gồm `n` số khác nhau sau khi đổi chỗ, giá trị tuyệt
đối không quá 10^9. Một phần có thể rỗng. Dòng thứ ba gồm `q` câu hỏi.

### Kết quả
Với mỗi câu hỏi, in một dòng gồm vị trí tính từ 1, hoặc `-1` nếu `x` không xuất hiện.

> Trước hết hãy tìm số nhỏ nhất bằng tìm kiếm nhị phân: so sánh số ở giữa với số cuối cùng. Sau đó tìm trong
> phần phù hợp.
