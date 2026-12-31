Mỗi bước bạn thay đổi một chữ số nhị phân của một số. Cần bao nhiêu bước để biến `a` thành `b`? Hãy
cộng các đáp án của mọi cặp số trong một dãy.

### Dữ liệu vào
Dòng đầu gồm `n` (2 ≤ n ≤ 10^5). Dòng thứ hai gồm `n` số nguyên từ 0 đến 10^9.

### Kết quả
Tổng số bước của mọi cặp vị trí khác nhau.

> Hãy xét riêng từng chữ số nhị phân. Nếu `k` trong `n` số có chữ số 1 ở đó thì có `k · (n - k)` cặp
> khác nhau ở chữ số này.
