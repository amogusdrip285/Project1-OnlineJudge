Một công ty có `n` nhân viên. Nhân viên 1 là giám đốc; mỗi người khác có đúng một sếp trực tiếp, và
mọi người đều ở dưới quyền giám đốc. Với mỗi nhân viên, hãy đếm số người ở dưới quyền họ, trực tiếp
hoặc gián tiếp.

### Dữ liệu vào
Dòng đầu gồm `n` (1 ≤ n ≤ 50000). Dòng thứ hai gồm `n - 1` số nguyên: sếp của các nhân viên 2, 3, …,
`n`. Khi `n = 1`, dòng này để trống.

### Kết quả
`n` số trên một dòng: số người dưới quyền của từng nhân viên.

> Số thứ tự của sếp có thể lớn hơn số thứ tự của cấp dưới. Cây cũng có thể là một chuỗi gồm 50000
> người, quá sâu cho đệ quy trong Python.
