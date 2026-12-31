`n` thị trấn được nối bởi `n - 1` con đường. `m` xe tải, mỗi xe chạy theo hành trình duy nhất giữa
hai thị trấn. Mỗi con đường có bao nhiêu xe tải đi qua?

### Dữ liệu vào
Dòng đầu gồm `n` và `m` (2 ≤ n ≤ 10^5, 1 ≤ m ≤ 10^5). Mỗi dòng trong `n - 1` dòng tiếp theo gồm hai
thị trấn của một con đường. Mỗi dòng trong `m` dòng tiếp theo gồm điểm đầu và điểm cuối của một xe
tải.

### Kết quả
Một dòng gồm `n - 1` số: số xe tải trên mỗi con đường, theo thứ tự trong dữ liệu vào.

> Đây là mảng hiệu trên cây: +1 tại điểm đầu và điểm cuối, -2 tại tổ tiên chung thấp nhất của chúng.
> Sau đó cộng dồn từ lá lên gốc.
