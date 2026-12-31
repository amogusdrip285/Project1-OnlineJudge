`n` chiếc bạt nhún xếp thành một hàng. Từ bạt `i`, bạn bay sang phải `a_i` vị trí. Hãy xử lý `q`
lệnh: `1 i x` đặt `a_i` thành `x`; `2 i` hỏi bắt đầu từ bạt `i` thì cần bao nhiêu lần nhảy để ra
khỏi hàng.

### Dữ liệu vào
Dòng đầu gồm `n` và `q` (1 ≤ n, q ≤ 5 · 10^4). Dòng thứ hai gồm các số `a_i`. Mỗi dòng trong `q`
dòng tiếp theo là một lệnh. Mọi `a_i` và `x` đều từ 1 đến `n`. Có ít nhất một câu hỏi.

### Kết quả
Với mỗi câu hỏi, in đáp án trên một dòng.

> Hãy chia hàng thành các khối khoảng `√n` vị trí. Với mỗi vị trí, lưu số lần nhảy để ra khỏi khối và
> nơi rơi xuống. Một thay đổi chỉ ảnh hưởng đến khối của nó.
