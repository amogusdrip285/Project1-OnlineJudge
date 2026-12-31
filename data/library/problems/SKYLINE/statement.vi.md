`n` toà nhà nằm dọc một con phố. Toà nhà `i` chiếm đoạn phố từ `l_i` đến `r_i` và cao `h_i`. Nhìn từ
xa chỉ thấy đường viền chung của chúng. Hãy mô tả đường viền bằng những chỗ mà độ cao thay đổi.

### Dữ liệu vào
Dòng đầu gồm `n` (1 ≤ n ≤ 10^5). Mỗi dòng trong `n` dòng tiếp theo gồm `l_i`, `r_i` và `h_i` (0 ≤
l_i < r_i ≤ 10^9, 1 ≤ h_i ≤ 10^9).

### Kết quả
Dòng đầu là số lần thay đổi. Sau đó mỗi lần thay đổi một dòng, từ trái sang phải: vị trí và độ cao
mới. Độ cao cuối cùng là 0.

> Hãy đi từ trái sang phải và dừng ở nơi một toà nhà bắt đầu hoặc kết thúc. Giữ độ cao của mọi toà nhà
> tại vị trí đó và chỉ nhìn giá trị lớn nhất.
