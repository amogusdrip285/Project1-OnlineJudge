Trong một giải đấu có `n` đội, mỗi trận thắng được một điểm và không có trận hoà. Bạn biết số điểm
hiện tại và số trận mà mỗi hai đội còn đấu với nhau. Những đội nào vẫn có thể kết thúc với số điểm
không ít hơn mọi đội khác?

### Dữ liệu vào
Dòng đầu gồm `n` (2 ≤ n ≤ 20). Dòng thứ hai gồm điểm của các đội, từ 0 đến 1000. Mỗi dòng trong `n`
dòng tiếp theo gồm `n` số từ 0 đến 50: số thứ `j` trên hàng `i` cho biết `i` và `j` còn đấu bao
nhiêu trận. Bảng đối xứng, trên đường chéo toàn số 0.

### Kết quả
Với mỗi đội, in `YES` hoặc `NO` trên một dòng.

> Hãy cho đội đó thắng mọi trận của mình. Điểm của các trận khác phải được chia sao cho không ai có
> nhiều hơn: điểm chảy từ các trận đấu qua các đội, và mỗi đội có một giới hạn.
