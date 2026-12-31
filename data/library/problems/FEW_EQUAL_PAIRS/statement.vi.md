Hãy cắt một dãy `n` số thành đúng `k` phần gồm các số liền nhau. Trong mỗi phần, đếm số cặp số bằng
nhau. Tổng nhỏ nhất có thể của các số đếm này là bao nhiêu?

### Dữ liệu vào
Dòng đầu gồm `n` và `k` (1 ≤ n ≤ 2 · 10^4, 1 ≤ k ≤ 20, k ≤ n). Dòng thứ hai gồm `n` số nguyên từ 1
đến `n`.

### Kết quả
Tổng nhỏ nhất.

> Khi điểm cuối của phần cuối cùng dịch sang phải, điểm bắt đầu tốt nhất của nó không bao giờ dịch
> sang trái. Vì vậy hãy giải điểm cuối ở giữa trước, rồi đến hai nửa (chia để trị). Chi phí của một
> đoạn có thể được cập nhật bằng hai con trỏ di chuyển.
