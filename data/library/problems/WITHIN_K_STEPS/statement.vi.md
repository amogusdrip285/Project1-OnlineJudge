Một mạng lưới `n` người tạo thành một cây. Tin nhắn của người `x` đến được mọi người cách không quá
`k` bước, tính cả `x`. Tin nhắn của mỗi người đến được bao nhiêu người?

### Dữ liệu vào
Dòng đầu gồm `n` và `k` (1 ≤ n ≤ 10^5, 0 ≤ k ≤ 20). Mỗi dòng trong `n - 1` dòng tiếp theo gồm hai
người quen nhau.

### Kết quả
`n` dòng: số người mà tin nhắn của người 1, 2, …, `n` đến được.

> Với mỗi nút, hãy đếm số nút bên dưới có khoảng cách 0, 1, …, `k`. Sau đó thêm các nút phía trên: lấy
> giá trị của nút cha rồi trừ đi phần đến từ chính nút đó.
