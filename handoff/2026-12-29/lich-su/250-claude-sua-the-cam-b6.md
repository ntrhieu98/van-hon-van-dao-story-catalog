# Sửa thế cầm Bút, Cung, Quạt của B6 theo game thật · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án xem [bản 29-6](249-claude-duyet-the-cam-b6.md) và **chưa duyệt** ba món: "Bút tay cầm kỳ quá không tự nhiên. Cung cầm chính giữa. Quạt nhích sang giữa một chút." Yêu cầu so với game tiên hiệp hàng đầu, nhất là Where Winds Meet và các game Trung Quốc. Issue: [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91).

Claude đã ghi "Đạt" nhầm cho ba món này, vì chỉ so với mẫu B5 trong dự án. Bản này đổi **thế cầm**, không vá thêm thế cũ.

## Game thật làm thế nào

Claude đã xem tận mắt các ảnh dưới. Chỉ tham khảo thế tay, không chép nhân vật hay hoa văn, không lưu ảnh vào repo.

| Món | Thấy ở đâu | Rút ra |
|---|---|---|
| Bút | Thượng Quan Uyển Nhi, Vương Giả Vinh Diệu: [tay giơ](https://game.gtimg.cn/images/yxzj/img201606/skin/hero-info/513/513-bigskin-1.jpg), [tay hạ](https://game.gtimg.cn/images/yxzj/img201606/skin/hero-info/513/513-bigskin-2.jpg), [cận ngón](https://game.gtimg.cn/images/yxzj/img201606/skin/hero-info/513/513-bigskin-5.jpg) | Nắm **gần đuôi cán**, ngòi **chúc xuống**, ngón cái và hai ngón đầu giữ nhẹ. Không ảnh nào dựng bút lên bằng cả nắm tay |
| Bút | [V4 đã duyệt](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-4/compare.png), hai hàng trên, cột 6 | Hướng phải cũng hạ bút dọc đùi, ngòi chúc ra trước. B6 đi ngược mẫu này |
| Cung | [Where Winds Meet](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/a8/3f/fa/a83ffa18-18c3-fe24-71a5-aa9f886f0004/1_U3001_U5149_U5f71_U7834_U754c_2688x1242.jpg/320x480bb.jpg) | Cung đứng, nắm tay ngay giữa, hai cánh lộ rõ như nhau. Đây là lúc giương cung, chưa tìm được ảnh đứng nghỉ |
| Quạt | [Nghịch Thủy Hàn](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/65/93/1f/65931fd5-0d04-f6f8-0afe-1fd46ef41fa4/5.jpg/320x480bb.jpg), [Tru Tiên](https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/bf/1d/1f/bf1d1f64-e099-f4b4-e93c-d3796fcaa3c6/9b3ecbc319c7ec5c474ea16a111b2aa8.jpg/406x228bb.jpg), [Where Winds Meet, video người chơi](https://www.youtube.com/watch?v=SS1QPclA2xI) | Quạt che một phần ngực, tay gần trục giữa thân |

Where Winds Meet: chưa tìm thấy vũ khí Bút. Mới xem ảnh tĩnh, **chưa xem chuyển động**.

## Kết quả kiểm lại 29-6

| Món | Câu | Lỗi |
|---|---|---|
| Bút | 2, 4 | Cả nắm tay siết cán dựng đứng như cầm đuốc, cẳng tay chìa ngang khỏi sườn |
| Cung | 4, 7 | Đo thì nắm đúng 0,50 thân cung, nhưng cánh trái nằm ngoài nền còn cánh phải chìm vào quần tối, nên mắt thấy nắm lệch |
| Quạt | 2, 4 | Bàn tay ở mép trái thân, quạt gần như nằm trọn ngoài người |

## Việc cần làm, chỉ trên Áo vải

Theo [bản phác, hàng trên là 29-6, hàng dưới là thế mới](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-6/claude-kiem/phac-the-moi.png) và [cỡ 90 px, từng cặp cũ rồi mới](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-6/claude-kiem/phac-90.png). Số ghép ở [phac-the-moi.py](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-6/claude-kiem/phac-the-moi.py). Bản phác ghép từ lớp cũ, **chỉ để căn vị trí**. Tọa độ trên ảnh 900 × 1120.

| Món | Bàn tay | Vũ khí | Cách làm |
|---|---|---|---|
| Bút | (386, 566), tay buông như tay cầm Đao | Giữ hình, chiều dài 329. Ngòi chúc xuống trái, nghiêng khoảng 32° so với phương đứng, đầu ngòi quanh (240, 773). Nắm ở **0,74** tính từ ngòi, đuôi cán ló trên cổ tay | Vẽ lại bàn tay, dùng cánh tay của Đao |
| Cung | (335, 435), khuỷu gập như tay Bút cũ | Giữ hình và cỡ. Gần đứng, nghiêng 12°, đầu trên lệch trái. Nắm đúng giữa đoạn quấn xanh. Dây về phía thân, đi **sau** cẳng tay, trước áo | Vẽ lại bàn tay, dùng cánh tay của Bút 29-6 |
| Quạt | (489, 451), tức dời phải 48, xuống 14 | Giữ nguyên quạt, tua, góc | **Chỉ dời lớp, không gọi ImageGen.** Bắp tay dời ít hơn, khoảng (30, 8), để vai còn liền |

- Điểm nắm Bút 0,74 thay mốc thử 0,61 cũ. Dùng chung cho mọi hướng về sau.
- Ở bản phác, tay Bút còn là nắm tay cầm Đao, và cổ tay Cung chưa xoay theo thân cung. Đây là hai chỗ phải vẽ.
- Đỉnh vai Bút 29-6 có nét chéo thừa, dưới ngón út có đầu viền ngắn. Cung dùng lại tay này thì dọn cả hai.

Prompt vẽ tay. Ảnh 1 là [Áo vải cầm Đao](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-6/dao-b6.png), ảnh 2 là [Áo vải cầm Bút 29-6](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-6/but-b6.png), ảnh 3 là bản phác ở trên.

```text
Transparent PNG sprite parts sheet. Draw TWO separate isolated RIGHT forearms with hands of the man in reference one,
each from the elbow cuff to the fingertips, at equal scale, with a wide empty gap. Match reference one exactly: dark
forearm wrap with thin crossing bands, one pale silver-blue cuff at each end, peach skin, dark contour width, painted
shading and hand size. The man faces three quarters toward the viewer's LEFT.
HAND 1, a large calligraphy brush carried at rest, bottom left figure of reference three: the arm hangs relaxed beside the
thigh, the wrist is loose and slightly bent. The rod passes through the fingers near its upper end and points DOWN and to
the LEFT, 32 degrees from vertical. Thumb, index and middle finger hold it lightly, the ring and little fingers curl
softly around it with small gaps. An elegant scholar's hand, never a clenched fist, never a torch or hammer grip. A short
end of the rod shows above the hand in front of the wrist.
HAND 2, holding the exact middle of a recurve bow, bottom middle figure of reference three, forearm angle of reference
two: the forearm comes forward to the LEFT, almost level, the wrist straight and firm. The rod is almost vertical, its
top leaning 12 degrees to the LEFT. It crosses the palm at a right angle to the forearm. Four fingers wrap around the far
side and return toward the viewer, the thumb closes over the front. The rod shows equally above and below the hand.
Both rods are plain, straight, round, flat solid magenta #FF00FF, with the same width above, inside and below the hand.
Five anatomically correct fingers on each hand, each with a complete dark outline. Clean smooth antialiased silhouette.
No weapon, no body, no armor, no glow, no shadow, no text.
```

Ghép như [bản 247](247-claude-ghep-ba-mon-b6.md): chỉ dời, phóng đều và xoay, không kéo xiên. Chỗ nối giấu dưới vòng bạc. Cán lấy từ lớp vũ khí thật, nằm trên lòng tay và dưới ngón, xóa hết que hồng.

## Tiêu chí hoàn thành

- [ ] Bút: ngòi chúc xuống, không chạm quần và giày. Ngón cái và hai ngón đầu giữ nhẹ, hai ngón còn lại cong hờ. Che vũ khí đi thì bàn tay vẫn như đang cầm bút, không phải nắm đấm.
- [ ] Bút: vai, bắp tay trùng lớp Đao. Cán rộng đều, không thắt ở lòng tay.
- [ ] Cung: từ tâm bàn tay tới hai đầu cung bằng nhau, lệch tối đa 3%. Mảng quấn xanh hoặc vàng lộ ra trên và dưới tay gần bằng nhau.
- [ ] Cung: ở 90 px đếm được cả hai cánh trên cát và đá. Cung không chạm mặt và tóc, dây không cắt qua cẳng tay.
- [ ] Quạt: tay ở (489, 451), sai tối đa 4 px. Mặt quạt đè lên ngực, thấy rõ mặt và cổ áo. Vai, khuỷu không hở, xem cả lớp tay riêng.
- [ ] Độ gồ viền tay Bút, Cung mức 95% tối đa 0,4 px theo `rough.py`.
- [ ] Đao, Kiếm, Thương, Trượng, tay không và thân nền trùng từng byte bản 29-6.
- [ ] Có ảnh 29-6 cạnh bản mới, lớp tay riêng, cận tay 7 lần trên hai nền, 90 px trên cát và đá, prompt đã dùng.

Lưu vào thư mục mới `ban-thu/b6-ao-vai-29-7/`. Phiên chính tự làm, không chia subagent vì đang thử thế mới. Xong thì giao Claude kiểm. Claude so lại với các ảnh game ở trên rồi mới mời chủ dự án xem, **trước khi** làm hai áo kia.

## Còn chờ và chưa kiểm

- **Chờ chủ dự án trả lời:** Đao trên ba áo và [dáng đi phải của nam B5](249-claude-duyet-the-cam-b6.md), [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54). Câu trả lời lần này không nhắc tới. Chưa duyệt thì chưa vẽ ba hướng còn lại.
- B6 chưa kiểm thở, đi, đánh, góc khác, bóng, thú cưỡi, giao diện và trong game. Bút chúc xuống cần kiểm lại khoảng hở với chân khi đi.
- Vệt sáng 1 px ở tay Đao của Bạch Vân Bào giữ như [bản 247](247-claude-ghep-ba-mon-b6.md#còn-chờ-và-chưa-kiểm).
- Các mục chờ kiểm chung, phase bị chặn và việc chờ duyệt giữ ở [bảng trạng thái](../../README.md#việc-và-trạng-thái), kể cả [ba đề xuất game chưa đăng](221-codex-trang-bi-12-o.md#đề-xuất-cho-repo-game-chưa-đăng).

## Không được ghi đè

`b6-ao-vai-29-6` (kể cả `claude-kiem/`), `b5-nam-di-29-5` và [toàn bộ danh sách bản 247](247-claude-ghep-ba-mon-b6.md#không-được-ghi-đè). Không commit hay `ship` hình V4 khi chưa có lệnh "merge V4".
