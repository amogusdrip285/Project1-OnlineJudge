Lấy một số bất kỳ trong `n` số (có thể không lấy số nào) và tính XOR của chúng. Viết mọi kết quả
khác nhau theo thứ tự tăng dần. Số nào ở vị trí `k`?

### Dữ liệu vào
Dòng đầu gồm `n` và `q` (1 ≤ n, q ≤ 10^5). Dòng thứ hai gồm `n` số nguyên từ 0 đến 10^18. Dòng thứ
ba gồm `q` vị trí `k` (1 ≤ k ≤ 10^18).

### Kết quả
Mỗi câu hỏi một dòng: kết quả ở vị trí `k`, hoặc `-1` nếu có ít kết quả hơn. Vị trí đầu tiên luôn là
số 0.

> Hãy dựng một cơ sở mà mỗi bit cao nhất chỉ xuất hiện trong một số. Khi đó các chữ số nhị phân của
> `k - 1` cho biết ngay phải dùng những số nào của cơ sở.
