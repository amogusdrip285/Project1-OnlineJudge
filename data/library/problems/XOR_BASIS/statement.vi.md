Cho `n` số, hãy chọn một vài số (hoặc không chọn số nào) rồi xor tất cả lại. Có bao nhiêu kết quả
khác nhau, và những số nào được hỏi có thể là kết quả?

### Dữ liệu vào
Dòng đầu gồm `n` và `q` (1 ≤ n, q ≤ 50000). Dòng thứ hai gồm `n` số nguyên và dòng thứ ba gồm `q` số
nguyên, tất cả từ 0 đến 10^18.

### Kết quả
Dòng đầu là số kết quả khác nhau. Tiếp theo, với mỗi số trong `q` số, in `YES` nếu nó có thể là kết
quả, ngược lại in `NO`.

> Đây là phép khử Gauss, trong đó mỗi số là một hàng gồm 60 bit.
