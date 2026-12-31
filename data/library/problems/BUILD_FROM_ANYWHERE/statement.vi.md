Một bản thiết kế có `n` trạm tạo thành một cây. Bạn xây một trạm trước; sau đó mỗi trạm mới phải là
hàng xóm của một trạm đã xây. Có bao nhiêu thứ tự xây mọi trạm nếu bắt đầu từ trạm 1? Còn từ trạm 2,
…, `n` thì sao?

### Dữ liệu vào
Dòng đầu gồm `n` (1 ≤ n ≤ 10^5). Mỗi dòng trong `n - 1` dòng tiếp theo gồm hai trạm kề nhau.

### Kết quả
`n` dòng: số thứ tự theo modulo 1000000007 khi trạm 1, 2, …, `n` được xây đầu tiên.

> Với trạm đầu tiên cố định, đáp án là `n!` chia cho kích thước của mọi cây con. Khi điểm bắt đầu
> chuyển sang hàng xóm, chỉ có hai kích thước thay đổi.
