Một mẫu và một văn bản gồm các chữ cái từ `a` đến `z` và các dấu hỏi chấm. Một dấu hỏi chấm, trong
mẫu hay trong văn bản, khớp với mọi chữ cái. Mẫu khớp với văn bản ở những vị trí nào?

### Dữ liệu vào
Dòng đầu là văn bản, dòng thứ hai là mẫu. Văn bản có không quá 10^5 ký tự, và mẫu không dài hơn văn
bản.

### Kết quả
Dòng đầu là số vị trí, dòng thứ hai là các vị trí (đếm từ 1) theo thứ tự tăng dần (để trống nếu
không có).

> Hãy gán cho mỗi chữ cái một số và mỗi dấu hỏi chấm số 0. Mẫu `p` khớp đúng khi tổng
> `p · t · (p - t)^2` trên mọi chữ cái của nó bằng 0. Khai triển thành ba tích đa thức, với mẫu được
> viết ngược.
