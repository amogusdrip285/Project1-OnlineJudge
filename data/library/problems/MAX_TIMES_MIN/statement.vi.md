Với mỗi đoạn của một dãy, lấy số lớn nhất nhân với số nhỏ nhất. Tổng của mọi tích này là bao nhiêu?

### Dữ liệu vào
Dòng đầu gồm `n` (1 ≤ n ≤ 10^5). Dòng thứ hai gồm `n` số nguyên từ 0 đến 10^9.

### Kết quả
Tổng theo modulo 1000000007.

> Hãy cắt dãy ở giữa và xét các đoạn đi qua chỗ cắt. Khi đầu trái lùi ra xa, các vị trí mà phần trái
> còn quyết định giá trị lớn nhất và nhỏ nhất chỉ dịch sang phải. Ở khoảng giữa, hãy dùng tổng cộng
> dồn.
