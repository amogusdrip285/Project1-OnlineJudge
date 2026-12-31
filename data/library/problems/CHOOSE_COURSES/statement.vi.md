Bạn phải học đúng `k` trong `n` môn. Môn `i` cho `c_i` điểm. Nhiều môn cần học một môn khác trước;
chỉ được học chúng nếu bạn cũng học môn đó. Tổng điểm lớn nhất là bao nhiêu?

### Dữ liệu vào
Dòng đầu gồm `n` và `k` (1 ≤ k ≤ n ≤ 2000). Dòng thứ `i` trong `n` dòng tiếp theo gồm môn mà môn `i`
cần (0 nếu không cần) và số điểm `c_i` (1 ≤ c_i ≤ 10^6). Không môn nào cần chính nó, dù trực tiếp
hay qua các môn khác.

### Kết quả
Tổng điểm lớn nhất.

> `best[x][j]` là kết quả tốt nhất với `j` môn trong cây con của `x`, có chứa `x`. Hãy ghép lần lượt
> từng nút con. Nếu chỉ xét đến kích thước của các cây con thì tổng cộng mất `n²` bước.
