# Sửa Đao, Bút, Cung, Quạt của B6 · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án xem [ba áo](242-claude-duyet-ba-ao-va-dang-di.md) và trả lời: "bút đao(bị ngược mũi) cung quạt chưa ổn, studio game review lại". Claude kiểm lại, **cả bốn món chưa đạt**. Các lượt trước chỉ soi mép cán và ngón tay, không đặt cạnh mẫu nên ghi đạt nhầm. Issue: [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91).

## Kết quả kiểm lại

Xem [B6 cạnh B5, V4 đã duyệt và Đạo Ảnh](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-3/claude-kiem/bon-mon.png). Góc ¾, ảnh tĩnh, lỗi giống nhau ở cả ba áo.

| Món | Câu | Lỗi | Mẫu đúng |
|---|---|---|---|
| Đao | 4 | **Lưỡi ngược.** Cạnh sắc quay lên trời, sống đao quay xuống đất, mũi quặp xuống. Đầu rồng ở chắn tay cũng quay ngược vào chân | Cạnh sắc quay xuống đất, mũi cong vểnh ra ngoài: [B5](../../../assets/imagegen/sheets/characters/ban-thu/b5-thanh-phong-29/dao/chech.webp), [Hạ Hầu Liệt](../../../assets/imagegen/sheets/characters/nhan-vat/cast-namcung.png) hàng 1 khung 4 |
| Bút | 2, 4 | Tay duỗi xa thân, nắm như cầm dùi hay đuốc. Điểm nắm ở 0,54 chiều dài tính từ ngòi, trong khi mốc đã chốt là 190/310, tức 0,61 | Khuỷu gập sát sườn, tay trước đai, ngòi ngang hàm: [B5](../../../assets/imagegen/sheets/characters/ban-thu/b5-but-trung-29/chech.png) |
| Cung | 2, 4 | Cung chếch khoảng 41° so với phương ngang, đầu trên vươn ngang vai, đầu dưới chắn đùi. Bàn tay úp rũ lên thân cung, không thấy ôm | Cung hạ thấp gần ngang trước đùi: [B5](../../../assets/imagegen/sheets/characters/ban-thu/b5-thanh-phong-29/cung-4/chech.webp). Riêng điểm nắm của B5 lệch khỏi giữa, không theo |
| Quạt | 4, 7 | **Sai cấu tạo.** Quạt xếp bị gắn thêm một cán dài dưới chốt, trông như quạt tròn. Tay duỗi thẳng, giơ quạt ra xa người | Tay cầm ngay chốt, quạt xòe trước ngực, dưới cằm: [B5](../../../assets/imagegen/sheets/characters/ban-thu/b5-thanh-phong-29/quat/chech.webp), [Tô Vấn](../../../assets/imagegen/sheets/characters/nhan-vat/cast-thanhthuy.png) hàng 1 khung 2, 3 |

Không có Đạo Ảnh nào dùng Bút hoặc Cung để đối chiếu. Kiếm, Thương, Trượng và tay không khớp B5, giữ nguyên. Các câu 1, 3, 5, 8, 9 khi chuyển động, 10 và 11 chưa kiểm hoặc không áp dụng.

## Việc 1 · Lật Đao cho cả ba áo, chỉ bằng script

Lật lớp vũ khí qua trục cán, nghiêng 30,8° và đi qua điểm nắm (389, 565). Tay, góc và chiều dài giữ nguyên. Claude đã thử, [trước và sau ở hàng dưới, cả người ở hàng trên](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-3/claude-kiem/dao-lat-thu.png), chép công thức từ [dao-lat-thu.py](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-3/claude-kiem/dao-lat-thu.py). Soi lại mép cán ở lòng tay sau khi lật.

## Việc 2 · Vẽ lại tay Bút, Cung, Quạt, chỉ trên Áo vải

Làm một áo trước để chốt thế cầm. **Chưa vẽ hai áo kia.** Tọa độ trên ảnh 900 × 1120, theo [bản phác vị trí](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-3/claude-kiem/phac-vi-tri.png), vòng đỏ là bàn tay. Phác bằng [script](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-3/claude-kiem/phac-vi-tri.py), chỉ để căn, không phải hình mẫu.

| Món | Bàn tay | Vũ khí |
|---|---|---|
| Bút | (385, 440), khuỷu gập sát sườn | Nghiêng 28° so với phương đứng, ngòi lên phía trái. Giữ hình và chiều dài 329. Nắm ở 0,61 tính từ ngòi |
| Cung | (350, 590), tay buông, mu tay ở trên | Nghiêng 18° so với phương ngang, đầu bên trái cao hơn. Thu còn 0,83, tức 52% chiều cao người như B5, để không chạm tay trái. Nắm đúng giữa đoạn quấn xanh. Dây ở phía trên, đi sau cẳng tay và trước áo |
| Quạt | (440, 440), khuỷu gập, tay trước mép đai | Bỏ hẳn cán dưới chốt. Hai nan cái chụm về chốt, chốt nằm trong tay, thêm một tua ngọc nhỏ. Trục quạt nghiêng trái 32°, mép trên dưới cằm, không che mặt. Giữ tranh thủy mặc |

Bút và Quạt có cẳng tay đi **trước** thân, khác các thế cũ. Tách tay thành hai lớp: bắp tay sau thân, cẳng tay và bàn tay trước thân. Chỗ nối giấu trong nếp áo ở khuỷu.

Prompt vẽ tay. Ảnh 1 là [Áo vải tay không](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-3/tay-khong-b6.png). Ảnh 2, 3, 4 là mẫu B5 của Bút, Cung, Quạt ở bảng trên.

```text
Transparent PNG sprite parts sheet. Draw THREE separate isolated RIGHT arms of the man in reference one, from a complete
rounded shoulder cap to the fingertips, at equal scale with wide empty gaps. Same plain dark indigo sleeve, same dark
forearm wrap with thin crossing bands and one pale silver-blue band at each end, same peach skin, same dark contour
width, same painted shading. The man faces three quarters toward the viewer's LEFT.
ARM 1, holding a brush, pose of reference two: the elbow is tucked close to the ribs and bent sharply, the short
foreshortened forearm comes forward across the front of the waist, the hand is relaxed in front of the belt. The rod
rests along the thumb and index finger, the other three fingers wrap it loosely, like a scholar holding a large brush,
not a clenched fist and not a torch. The rod leans 28 degrees from vertical, its top toward the upper left.
ARM 2, holding a bow, pose of reference three: the arm hangs relaxed beside the hip, the wrist is straight. The back of
the hand faces up and toward the viewer, four fingers wrap DOWN and fully around the rod, thumb closing from behind.
The rod is nearly horizontal, tilted 18 degrees, its left end higher, and shows on both sides of the fist.
ARM 3, holding the closed pivot end of a folding fan, pose of reference four: the elbow is bent close to the body, the
forearm rises across the lower chest, the hand is just above the belt. Thumb on the near side, fingers behind. The rod
is very short: it only comes out ABOVE the hand toward the upper left, 32 degrees from vertical. Nothing below the hand.
Every rod is plain, straight, round, flat solid magenta #FF00FF, passing through the closed palm.
Five anatomically correct fingers, each with a complete dark outline. No weapon, no body, no armor, no glow, no shadow,
no text.
```

Prompt vẽ quạt rời. Ảnh 1 là lớp [quat-weapon.png](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-4/quat-weapon.png).

```text
Edit this isolated Chinese folding fan on a transparent background. Keep the fan leaf, the ink landscape, the red sun,
the gold rim and the black ribs exactly as they are. REMOVE the long handle below the pivot completely. Make it a real
folding fan: two solid dark outer guard sticks and all the ribs converge at one small round rivet, and the guards end
just past the rivet in a short rounded tip. Hang one small pale jade bead with a short dark teal tassel from the rivet.
Same dark contour width and shading. No hand, no stick, no glow, no shadow, no text.
```

## Tiêu chí hoàn thành

- [ ] Đao, cả ba áo: cạnh sắc xuống đất, mũi vểnh ra ngoài như B5. Tay trùng từng pixel bản cũ. Không hở hay lộ cán cũ ở lòng tay.
- [ ] Bút: khuỷu gập, tay trước đai, ngòi không chạm mặt và tóc. Không còn giống cầm dùi.
- [ ] Cung: gần ngang, nắm đúng giữa, ngón ôm vòng, hai đầu cung không chạm tay trái hay mặt đất.
- [ ] Quạt: không còn cán. Tay ở chốt, quạt dưới cằm, thấy rõ mặt.
- [ ] Bắp tay và cẳng tay liền nhau, không hở ở khuỷu, vai và cổ tay trên nền sáng và tối.
- [ ] Đầu, thân, chân và bốn thế còn lại (Kiếm, Thương, Trượng, tay không) trùng từng pixel bản cũ.
- [ ] Có ảnh đặt cạnh B5 cùng cột, cận tay 7 lần trên hai nền, 90 px trên cát và đá, kèm prompt đã dùng.

Lưu vào thư mục mới: `b6-bay-mon-29-5/` và `b6-tu-van-bao-29-4/` cho Đao, `b6-ao-vai-29-4/` cho cả bốn món. Phiên chính tự làm, không chia subagent vì đang thử thế mới.

Xong thì giao Claude kiểm. Thế cầm trên Áo vải đạt thì Claude cho chủ dự án xem **trước khi** vẽ sang Bạch Vân Bào và Tử Vân Bào.

## Còn chờ và chưa kiểm

- **Chờ chủ dự án duyệt:** [dáng đi phải của nam B5](242-claude-duyet-ba-ao-va-dang-di.md), [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54). Câu trả lời ngày 29/12 chưa nói tới. Chưa duyệt thì chưa vẽ ba hướng còn lại.
- Vết nhỏ ở thế Bút của Áo vải và Bạch Vân Bào hết hiệu lực vì tay Bút được vẽ lại.
- B6 chưa kiểm thở, đi, đánh, góc khác, bóng, thú cưỡi, giao diện và trong game.
- Các mục chờ kiểm chung, phase bị chặn và việc chờ duyệt giữ ở [bảng trạng thái](../../README.md#việc-và-trạng-thái), kể cả [ba đề xuất game chưa đăng](221-codex-trang-bi-12-o.md#đề-xuất-cho-repo-game-chưa-đăng).

## Không được ghi đè

`b6-bay-mon-29-4`, `b6-tu-van-bao-29-3`, `b6-ao-vai-29-3` và [toàn bộ danh sách bản 240](240-claude-sua-can-but-b6.md#không-được-ghi-đè). Không commit hay `ship` hình V4 khi chưa có lệnh "merge V4".
