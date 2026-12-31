`n` thị trấn được nối bởi `n - 1` con đường có độ dài khác nhau. Một cuộc đua phải đi qua các thị
trấn khác nhau và có độ dài đúng bằng `k`. Cuộc đua như vậy có ít nhất bao nhiêu con đường?

### Dữ liệu vào
Dòng đầu gồm `n` và `k` (1 ≤ n ≤ 10^5, 1 ≤ k ≤ 10^6). Mỗi dòng trong `n - 1` dòng tiếp theo gồm hai
thị trấn và độ dài con đường giữa chúng (từ 0 đến 10^6).

### Kết quả
Số con đường ít nhất, hoặc `-1` nếu không có cuộc đua như vậy.

> Hãy xét mọi cuộc đua đi qua trọng tâm. Với mỗi độ dài đến `k`, lưu số con đường ít nhất để đi xa
> trọng tâm như vậy. So sánh mỗi phần với các phần trước nó.
