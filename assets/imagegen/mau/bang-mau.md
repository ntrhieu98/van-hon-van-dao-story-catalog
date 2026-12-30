# Bảng màu tông lạnh, phong cách Tiên Nghịch

**Chủ dự án chốt ngày 29/12/2026:** "OK theo recommend nhé, cả phần màu sắc luôn nhé". Hướng chung: lạnh, cô tịch, tương phản cao, áp dụng toàn game. Chưa hình nào trong game bị đổi, hình vẽ mới vẫn phải duyệt từng bộ.

## Đã chốt

| Phần | Luật |
|---|---|
| Map | Mức đậm: bão hòa × 0,6, pha 35% ba màu đích, độ sáng × 0,92. Giữ đỏ cam của đèn và dung nham |
| Ánh sáng chính | Vẫn từ trên bên trái, ngả kem `#FFF3D6`, để da còn ấm |
| Viền sáng nhân vật | `#9AD8E8`, dày 0,5–0,75 px ở cỡ 90 px, chỉ phía trên bên trái của tóc và vai. Vẽ tay hoặc shader, không dùng script, không viền kín người |
| Áo | Thiên về trắng ngà, đen mực, lam trầm. Mỗi áo giữ một màu nhấn riêng, Tử Vân Bào vẫn tím và vàng |
| Chiêu, lớp dưới | Khói `#16161C`, nở 3 px, mờ 6 px, độ đậm 55% với khung 256 px, nằm dưới nhân vật. Tạo bằng script |
| Chiêu, lớp trên | Chỉ cộng sáng phần có độ sáng trên 0,7, ở mức 50% |
| Công pháp | Cực Cảnh, Huyết Lôi `#E61E2A` · Hồn Phách `#2AE8A0` · Thiên Lôi `#A259FF` · Kiếm Ý `#5CE1FF` |
| Tám hệ vũ khí | Giữ màu nhận diện của mình ở [bảng dưới](#tám-hệ-so-với-bốn-màu-chiêu), không đổi theo bốn màu công pháp |
| Vòng dưới chân khi vận công | Không dùng vòng đỏ, vì đỏ là báo đòn của boss |

Áp dụng cho bộ hình bắt đầu vẽ từ nay. Bộ đang vẽ dở thì theo ảnh mẫu của bộ đó, để các khung không lệch màu nhau.

## Màu đích

| Phần | Màu |
|---|---|
| Map | Độ bão hòa 20–35%. Đá xám lạnh `#3A434A`, xanh chàm tối `#25272E`, sương bạc `#A7B6BD` |
| Nhân vật | Trắng ngà, đen mực, xanh lam trầm. Viền sáng lạnh `#9AD8E8` |
| Chiêu | Khói tối nằm dưới (Multiply hoặc Normal), lõi sáng gắt nằm trên (Additive) |
| Cực Cảnh, Huyết Lôi | `#E61E2A` |
| Hồn Phách | `#2AE8A0`, khói đen `#16161C` |
| Thiên Lôi | `#A259FF` |
| Kiếm Ý | `#5CE1FF` |

## Kết quả thử

Ảnh trước và sau nằm trong `bang-mau/` trên máy, không đưa lên Git.

| Phần | Làm được bằng script? | Cách cho kết quả tốt nhất | Chỗ không nên áp cứng |
|---|---|---|---|
| Map | Được, bảy cảnh đã thử đều không phải vẽ lại | **Mức đậm:** bão hòa × 0,6, pha 35% ba màu đích, giữ đỏ cam rực của đèn và dung nham, độ sáng × 0,92 | Ép 100% ba màu: tuyết, sa mạc và núi lửa trông như một vùng |
| Áo | Đổi màu được, nét vẫn sạch | Giữ da và một màu nhấn riêng cho mỗi áo | Đổi hết sang xanh lam: Tử Vân Bào mất tím, vàng và gần giống Áo vải |
| Viền sáng nhân vật | Chưa được. Script tạo sọc phẳng, đứt đoạn | Vẽ tay hoặc shader trong game. Dày 0,5–0,75 px ở cỡ 90 px, chỉ phía trên bên trái | Viền kín quanh người: trông như đang được chọn. Tóc đen mực vẫn chìm vào nền đêm |
| Khói tối của chiêu | Được, tạo từ chính hình chiêu. Đã thử khung 4 của ba chiêu | `#16161C`, nở 3 px, mờ 6 px, độ đậm 55%, đặt dưới nhân vật, với khung 256 px | Nở từ 6 px hoặc đậm từ 70%: thành mảng đen. Nền đêm gần như không thấy khác |
| Lõi sáng của chiêu | Được | Chỉ cộng sáng phần có độ sáng trên 0,7, ở mức 50% | Lấy rộng hơn thì kiếm và thương cháy trắng, mất màu |

`map-truoc-sau.png` xếp ba cột: gốc, mức nhẹ, mức đậm. Mức nhẹ đưa bão hòa trung vị về khoảng 26% nhưng tuyết, núi lửa và thành gần như không đổi khi nhìn bằng mắt, nên chọn mức đậm. Đạo cụ ấm như trống, đống rơm vẫn còn rực ở cả hai mức.

## Tám hệ so với bốn màu chiêu

| Hệ | Màu đang dùng | Gần màu đích nào |
|---|---|---|
| Kiếm | Lam đậm `#315AC9` | Kiếm Ý, nhưng đậm hơn |
| Đao | Đỏ `#AC1910` | Huyết Lôi |
| Thương | Tím `#7945B2` | Thiên Lôi |
| Bút | Tím mực, vàng `#7D5497` | Thiên Lôi, dễ lẫn với Thương |
| Cung, Quạt | Lục `#27975F`, `#26815D` | Hồn Phách, vốn đã khó phân biệt với nhau |
| Trượng | Lam ngọc `#57A7B5` | Kiếm Ý, dễ lẫn với Kiếm |
| Quyền | Cam đất `#AF4F18` | Không có |

Đã chốt: bốn màu trên dành cho công pháp, tám hệ vũ khí giữ màu nhận diện của mình. Cả hai cùng dùng khói tối và lõi sáng.

## Quan hệ với luật cũ

- [Bảng màu V4](../../../docs/nhan-vat-v4.md#tạo-hình-và-màu) lấy ngọc, kem ngà và vàng ấm làm màu nhận diện, ánh sáng ngả kem `#FFF3D6`. Ánh sáng chính này giữ nguyên, chỉ thêm viền lạnh.
- [Phong cách VFX đã chốt](../../../handoff/2026-12-29/chot-phong-cach-vfx.md) đã có lõi sáng, mép sắc. Khói tối là phần thêm.

Đã cập nhật bảng màu V4, `docs/do-hoa-v4.md` và các khối người, bản đồ, hiệu ứng của prompt.

## Chưa kiểm

Trong game thật, 26 địa điểm còn lại, mục tiêu địch đứng dưới khói, chiêu nét mảnh như Trượng, và đổi màu trên B5.
