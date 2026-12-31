Bạn có một danh sách gồm `k` từ, mỗi từ dùng bao nhiêu lần cũng được. Có bao nhiêu cách viết một văn
bản cho trước thành một dãy các từ trong danh sách?

### Dữ liệu vào
Dòng đầu là văn bản có không quá 5000 chữ cái thường. Dòng thứ hai gồm `k` (1 ≤ k ≤ 10^5). Mỗi dòng
trong `k` dòng tiếp theo gồm một từ khác nhau. Tất cả các từ cộng lại có không quá 10^6 chữ cái.

### Kết quả
Số cách theo modulo 1000000007.

> `ways[i]` đếm số cách viết văn bản từ chữ cái `i` trở đi. Hãy đi dọc văn bản trong cây trie chứa mọi
> từ: mỗi chỗ kết thúc một từ cho thêm một khả năng.
