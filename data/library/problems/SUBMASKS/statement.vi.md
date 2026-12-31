Có `k` loại quả, ứng với các bit từ 0 đến `k - 1`. Mỗi bạn trong `n` bạn có một giỏ, cho bởi một số
mà các bit cho biết những loại quả bên trong. Với mỗi tập trong `q` tập các loại quả: có bao nhiêu
giỏ chỉ chứa các loại quả thuộc tập đó?

### Dữ liệu vào
Dòng đầu gồm `k`, `n` và `q` (1 ≤ k ≤ 17, 1 ≤ n, q ≤ 10^5). Dòng thứ hai gồm `n` giỏ, dòng thứ ba
gồm `q` tập, tất cả là các số từ 0 đến `2^k - 1`.

### Kết quả
Với mỗi tập, in số lượng trên một dòng.

> Bắt đầu bằng số giỏ bằng đúng mỗi tập. Sau đó xét lần lượt từng bit: một tập có bit đó nhận thêm số
> đếm của chính tập ấy khi bỏ bit này.
