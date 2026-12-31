Có `n` đống sỏi và một tập `S` các số. Mỗi lượt, người chơi chọn một đống và lấy đi `s` viên, trong
đó `s` là một số trong `S`. Ai không đi được thì thua. Nếu cả hai chơi tối ưu thì ai thắng?

### Dữ liệu vào
Dòng đầu gồm `k` và `k` số khác nhau của tập `S` (1 ≤ k ≤ 50, các số từ 1 đến 10^4). Dòng thứ hai
gồm `t` (1 ≤ t ≤ 1000). Mỗi ván gồm một dòng: `n` (1 ≤ n ≤ 100) và kích thước các đống, từ 0 đến
10^4.

### Kết quả
Với mỗi ván, in `FIRST` hoặc `SECOND` trên một dòng.

> Mỗi đống có một số Grundy: số nhỏ nhất không nằm trong các số Grundy mà bạn có thể đi đến. Hãy kết
> hợp các đống bằng phép XOR.
