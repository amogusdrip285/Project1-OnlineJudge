Có `n` cây trồng thành một hàng. Trong `m` ngày, mỗi ngày bạn tưới `w` cây cạnh nhau và mỗi cây đó
cao thêm 1. Bạn muốn cuối cùng cây thấp nhất cao nhất có thể. Nó có thể cao bao nhiêu?

### Dữ liệu vào
Dòng đầu gồm `n`, `m` và `w` (1 ≤ w ≤ n ≤ 10^5, 1 ≤ m ≤ 10^5). Dòng thứ hai gồm chiều cao của các
cây, từ 1 đến 10^9.

### Kết quả
Chiều cao lớn nhất có thể của cây thấp nhất.

> Hãy đoán chiều cao. Sau đó đi từ trái sang phải: cây nào vẫn còn quá thấp thì phải tưới bằng các
> đoạn bắt đầu từ nó. Mảng hiệu giúp theo dõi các đoạn này.
