Một vùng biển gồm `n` nhân `m` ô, tất cả là nước. Lần lượt, từng ô trở thành đất liền. Sau mỗi bước,
có bao nhiêu hòn đảo? Các ô đất chung cạnh thuộc cùng một đảo.

### Dữ liệu vào
Dòng đầu gồm `n`, `m` và `k` (1 ≤ n, m ≤ 500, 1 ≤ k ≤ 10^5). Mỗi dòng trong `k` dòng tiếp theo gồm
hàng và cột của ô trở thành đất liền. Một ô đã là đất liền có thể được nêu lại; khi đó không có gì
thay đổi.

### Kết quả
Sau mỗi bước, in số hòn đảo trên một dòng.

> Ô đất mới trước hết tạo thêm một hòn đảo. Sau đó nó nối với từng hòn đảo bên cạnh, và mỗi lần nối
> hai đảo khác nhau thì số đảo giảm một.
