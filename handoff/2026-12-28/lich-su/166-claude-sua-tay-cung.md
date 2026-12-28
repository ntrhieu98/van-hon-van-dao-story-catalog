# Phase 1D · Vẽ lại bàn tay Cung hướng xuống · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án xem [bản xin duyệt Phase 1D](../lich-su/165-claude-xin-duyet-1d.md): "Ổn hết còn mới xuống cung, bàn tay cầm cung bị ngược, mu bàn tay phải trên". Vậy bảy vũ khí và mọi tư thế khác đã duyệt, **chỉ còn một bàn tay: Cung hướng xuống**. Issue: [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74).

## Sai ở đâu

[Bàn tay hiện tại cạnh các bàn tay đã duyệt](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-3/claude-kiem/tay-nguoc.png), ô 2: ngón cái và khe nắm quay ra trước, đầu ngón cuộn ngược lên, tức là lòng bàn tay ngửa. Tay buông cầm cung thì phải úp: mu bàn tay ở trên, ngón vòng xuống dưới. Lỗi do lời vẽ ở bản 159 và 160 dặn ngón cái khép phía trước, **không dùng lại prompt đó**.

## Bàn tay phải thế nào

**Mẫu là ô "Thử B" trong [ảnh ghép thử](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-3/claude-kiem/thu-mu-ban-tay.png)**, dựng bằng [script](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-3/claude-kiem/thu-mu-ban-tay.py): lớp `right-cung-*-ngon` đã duyệt, xoay 44 độ ngược chiều kim đồng hồ quanh tâm nắm, đặt vào (143, 203) của khung 360. Không cần lớp `sau` của hướng phải.

- Mu bàn tay ở trên và quay về người xem. Bốn khớp ngón thành hàng song song với thân cung, bốn ngón vòng qua trước cán rồi ôm xuống dưới. Ngón cái khuất sau cán.
- Đây là tay phải: ngón trỏ ở phía thân người, ngón út ở phía ngoài. Vì vậy không lật gương tay Cung phải (ô "Thử A" bị ngược thứ tự ngón).

## Cách làm

Một bàn tay nên phiên chính tự làm, không chia subagent.

1. Chép `v4-vu-khi-3/` sang `v4-vu-khi-4/`, bỏ `claude-kiem/`.
2. Đặt bàn tay như Thử B. Phần còn thiếu là **cổ tay**: Thử B hở một khe và thừa một nét viền giữa bàn tay và ống tay áo. Vẽ cổ tay ngắn, thẳng theo ống tay áo, liền màu da, chui vào trong miệng tay áo. Xóa phần cổ tay cũ còn trong `down-cung-*-tay` nếu nó lộ ra.
3. Sửa bằng script nếu đủ sạch. Chưa sạch thì dùng ImageGen với ảnh 1 là ô Thử B phóng to, prompt dưới đây, rồi chỉ lấy phần bàn tay và cổ tay.
4. Tách `sau` và `ngon`, áp vào vị trí nắm của từng khung cho đủ 8 khung. Ghép lại Cung hướng xuống, dựng lại ảnh kiểm chung.

```text
Image 1 = a right hand gripping the handle of a bow, hand already in the correct pose. Keep the pose, size, position, finger order, skin color, line weight and light exactly.
Repaint ONLY the wrist so it joins the hand to the inside of the sleeve opening: short, relaxed, straight in line with the forearm, continuous skin with no seam, no gap and no outline crossing between hand and wrist.
The BACK of the hand is on top and faces the viewer. Four knuckles in a row parallel to the handle, four fingers wrap over the front of the handle and curl under it. The thumb is hidden behind the handle. No visible palm, no thumb in front, no fingertips curling upward.
Do not change the bow, the string, the sleeve or the robe. Uniform solid #FF00FF background.
```

## Tiêu chí hoàn thành

- [ ] Phóng 6 lần, đủ 8 khung: mu bàn tay ở trên, bốn ngón ôm xuống dưới cán, không thấy lòng bàn tay hay ngón cái ở phía trước.
- [ ] Cổ tay liền từ bàn tay vào trong tay áo: không khe hở, không đường ghép, không còn mẩu tay cũ.
- [ ] Cán đi vào và ra khỏi nắm tay thẳng hàng, hàng khớp lệch thân cung tối đa 10 độ. Dây không chạm tay.
- [ ] Cỡ tay bằng tay Cung phải và Kiếm xuống. Tay và cung lệch nhau tối đa 1 px khi thở.
- [ ] Vị trí và góc cung, tay áo, dáng người giữ nguyên. Chỉ 8 khung `1-cung-*` đổi, **160 khung còn lại và `vi-tri.csv` giống `v4-vu-khi-3` từng byte**.
- [ ] [Đo nét màu](../do-net-mau.py) `ok` ở 8 khung mới, không viền hồng.

**Kèm khi giao lại Claude:** ảnh 8 khung phóng 6 lần; ảnh bản 3, Thử B và bản 4 cạnh nhau; ảnh cỡ trong game trên cỏ và đá; prompt nếu có dùng ImageGen. Claude tự dựng ảnh duyệt và GIF.

## Đã kiểm và chưa kiểm

- Claude mới ghép Thử B ở khung 0, chưa ghép bảy khung còn lại. Nhìn phóng to thì tư thế và góc khớp, cổ tay còn hở như đã nêu.
- Chưa xem GIF phát liên tục và chưa chạy trong game. [Game #319](https://github.com/giathanh/van-hon-van-dao/issues/319) chờ #74 đóng.

## Tiếp theo

Claude kiểm bàn tay này. Đạt thì chủ dự án xem một ảnh, rồi đóng #74 và mở [Phase 2](../phase-v4.md#các-phase). Việc khác giữ theo [bảng trạng thái](../../README.md). [duyet.md](../../duyet.md) và câu 4 của mục studio trong [AGENTS.md](../../../AGENTS.md) đã sửa nhưng chưa commit, Claude `ship` ở lần giao chủ dự án tới.

## Không được ghi đè

`v4-vu-khi-3/` và [các tệp trong bản 163](../lich-su/163-claude-sua-cung-truong.md#không-được-ghi-đè). Chưa thay bộ đang dùng hay `ship` hình khi chưa có lệnh "merge V4".
