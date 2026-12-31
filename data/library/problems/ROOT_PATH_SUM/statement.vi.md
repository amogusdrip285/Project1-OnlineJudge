Nước chảy từ một con suối (nút 1) xuống một cây đường ống. Hãy xử lý `q` lệnh: `1 x v` thêm `v` lít
vào nút `x`; `2 x` hỏi tổng số lít đã thêm vào các nút trên đường từ con suối đến `x`, tính cả hai
đầu. Lúc đầu chưa thêm gì.

### Dữ liệu vào
Dòng đầu gồm `n` và `q` (1 ≤ n, q ≤ 10^5). Dòng thứ hai gồm nút cha của các nút từ 2 đến `n`. Mỗi
dòng trong `q` dòng tiếp theo là một lệnh (1 ≤ v ≤ 10^9). Có ít nhất một câu hỏi.

### Kết quả
Với mỗi câu hỏi, in đáp án trên một dòng.

> Thêm nước vào nút `x` chỉ làm thay đổi đáp án của các nút trong cây con của nó. Trên đường đi Euler,
> đó là một đoạn.
