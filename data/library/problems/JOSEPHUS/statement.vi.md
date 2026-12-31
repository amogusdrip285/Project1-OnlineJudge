`n` người được đánh số từ 1 đến `n` đứng thành vòng tròn. Bắt đầu đếm từ người 1, cứ đến người thứ
`k` thì người đó rời vòng; việc đếm tiếp tục từ người kế tiếp còn lại. Ai là người cuối cùng?

Với `n = 7` và `k = 3`, mọi người rời vòng theo thứ tự 3, 6, 2, 7, 5, 1, vậy người 4 còn lại.

### Dữ liệu vào
Một dòng gồm `n` và `k` (1 ≤ n ≤ 10^6, 1 ≤ k ≤ 10^9).

### Kết quả
Số thứ tự của người cuối cùng.

> Khi một người đã rời đi, phần còn lại chính là bài toán cũ với `n - 1` người và số thứ tự bị dịch
> đi.
