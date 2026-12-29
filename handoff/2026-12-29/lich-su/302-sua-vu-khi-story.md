# Sửa B7 lần 4, rồi sửa bảy vũ khí theo truyện · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

[#101](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/101) · [#102](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/102) · [Bản Codex giao](301-codex-kiem-vu-khi-story.md) · [Bảng việc còn lại](../../README.md#việc-và-trạng-thái)

Làm hai việc theo thứ tự, giao lại Claude một lần. Việc 1 mở đường cho mọi hình nhân vật khác nên làm trước. Việc 2 vướng thì vẫn giao việc 1.

## Việc 1: sửa mẫu nam B7 lần 4

Chưa có thư mục `b7-nhan-vat-4/`, nên việc này chưa làm. Theo đúng [bản sửa B7 lần 4](300-claude-sua-b7-lan-4.md): hai chỗ sửa trong `ghep.py`, không gọi ImageGen, đủ bốn tiêu chí ở đó.

## Việc 2: sửa bảy vũ khí

Lưu ở `assets/imagegen/sheets/characters/ban-thu/b7-vu-khi-story-2/`, giữ tên và cỡ PNG như `roi/` của lần 1. Chỉ sửa bản tách món. Không vẽ lại cả sheet.

| # | Món | Lỗi | Cách sửa |
|---|---|---|---|
| 1 | Thất Huyền Cầm | Chỉ có sáu dây ở phần lớn thân đàn. Dây ngoài cùng bên phải đứt từ y ≈ 210 đến y ≈ 600 trong `tach-mon.png` | Script: chép dây thứ sáu sang x ≈ 1405, chạy liền từ ngựa đàn trên xuống ngựa đàn dưới, nằm trên hoa văn |
| 2 | Phong Lôi Kiếm | Đốc kiếm chỉ có ngọc xanh. Theo [SEC-01 mục 2](../../../docs/story/factions/SEC-01-thien-phong-kiem-cac.md), mọi thanh đều khắc **thanh kiếm thẳng xuyên qua ba vòng gió xoắn** | ImageGen, chỉ vùng đốc kiếm, prompt A. Ghép lại lên hình cũ: lưỡi, chuôi, tua giữ từng điểm ảnh |
| 3 | Hàn Thiết Thương | Là thương quân dụng cấp Linh, nhưng hoa băng và chạm vàng làm nó ngang cấp Thánh. Sau này Bôn Lôi Thương và Trấn Bắc Kích không còn chỗ để đẹp hơn | ImageGen, prompt B. Lưu thêm `han-thiet-thuong-linh.png`, **giữ cả bản cũ** để chủ dự án chọn |
| 4 | Cả bảy, và bản thương mới | Ở cỡ người 90 px viền mảnh hơn viền B7; Kiếm, Tiêu, Quạt chìm vào nền sáng. Có 38–415 điểm mờ mỗi món nằm cách hình quá 4 px | Script, làm sau cùng: hàm `stroke` trong [so-90.py](../../../assets/imagegen/sheets/characters/ban-thu/b7-vu-khi-story-1/kiem/so-90.py) xóa điểm có alpha dưới 60 và thêm viền `#292536`; thêm bước lưu PNG và bản thương mới vào danh sách |

Xem [bảy món ở 90 px](../../../assets/imagegen/sheets/characters/ban-thu/b7-vu-khi-story-1/kiem/so-90.png), từ trên xuống: nền sáng chưa viền, nền sáng có viền, nền tối chưa viền, nền tối có viền. Xem [dây đàn và đốc kiếm phóng to](../../../assets/imagegen/sheets/characters/ban-thu/b7-vu-khi-story-1/kiem/day-dan-va-doc-kiem.png).

**Prompt A · đốc kiếm.** Ảnh 1: phần đốc cắt từ `phong-loi-kiem.png`, phóng 4 lần.

```text
Image 1 = the guard of a finished xianxia sword. Repaint ONLY the round center of the guard; keep the outer jade and gold cloud shape, size, angle, colors, line and light exactly.
Replace the green gem with a raised silver emblem: one straight upright sword passing through three stacked swirling wind rings, on a dark jade disc with a thin gold rim. Simple bold relief, the sword and all three rings clearly readable.
Transparent background. No glow, no text, no new ornaments.
```

**Prompt B · thương cấp Linh.** Ảnh 1: `han-thiet-thuong.png`. Ảnh 2: `b7-nhan-vat-3/chuan.png`, chỉ để theo nét và độ sạch.

```text
Image 1 = the pose, length, angle, light and tassel color to keep. Image 2 = line and finish reference only, do NOT draw the person.
One plain, well-used Chinese army spear made of cold iron, standing straight vertical, entire weapon visible: broad leaf-shaped steel head with a faint icy blue edge and light frost near the base, simple dark iron socket, blue horsehair tassel tied right under the head, long straight black iron pole with one dark leather wrap at the grip, plain iron butt cap.
Sturdy soldier's equipment, handsome but modest. NO ice crystal flower, NO gems, NO gold filigree. Bold clear silhouette, clean dark indigo outline #292536, two or three shading steps.
Transparent background, wide margin. No hands, glow, particles or text.
```

Mỗi prompt tối đa hai lượt cho cùng một lỗi. Vẫn chưa đạt thì giao lại kèm lỗi.

**Đạt khi:**

- [ ] Đàn đếm đủ bảy dây ở y = 250, 420 và 640 trong hệ tọa độ `tach-mon.png`.
- [ ] Phóng to đốc kiếm đọc được một thanh kiếm và ba vòng gió. Ngoài vùng đốc, hình trước khi thêm viền giống lần 1 từng điểm ảnh.
- [ ] Thương cấp Linh vẫn nhận ra là Hàn Thiết Thương ở 90 px, giản dị hơn bản cũ thấy rõ.
- [ ] Không còn điểm mờ cách hình quá 4 px. Viền không lấp lỗ tiêu, khe nan quạt hay khoảng giữa dây cung và thân cung.
- [ ] Có `so-90.png` của lần 2, gồm cả bản thương mới, và prompt đã dùng.

## Kết quả kiểm lần 1

| Studio review | Kết quả |
|---|---|
| 4, vũ khí | Kiểm được phần hình: lưỡi Đao có cạnh cong ngoài trơn, đọc rõ; Cung có dây thẳng và chỗ nắm ở giữa; Quạt có chốt. **Chưa kiểm** tay nắm và thế cầm |
| 6 | **Chưa đạt:** lỗi 4, viền mảnh hơn B7. Hướng sáng khớp |
| 7 | Đạt: tô màu và hình dáng bảy món phân biệt ngay ở 90 px. Tiêu mảnh nhất, rộng khoảng 3 px |
| 8, 11 | Đạt trên nền tối. Nền sáng chờ lỗi 4 |
| 12 | **Chưa đạt:** điểm mờ quanh hình |
| 9 | Chưa kiểm, chờ B7 được duyệt |

- **Theo truyện:** Xích Nham Ma Đao và Nguyệt Linh Tiêu đúng hồ sơ. Cung và Quạt không có mã, giữ làm vũ khí người chơi.
- **Quạt này không phải quạt của Tô Vấn.** [Hồ sơ của Tô Vấn](../../../docs/story/characters/supporting/CHR-101-to-van.md#5-ngoại-hình) tả quạt giấy có nan là trận kỳ thu nhỏ. Đừng dùng chung hình khi vẽ nhân vật đó.
- **Bản có linh khí** `bay-mon.png` chỉ để xem màu: mũi thương chạm mép, trăng che đầu thổi của tiêu. Linh khí sẽ là lớp riêng, làm sau khi B7 được duyệt.
- **Chưa kiểm trong game.** Cỡ từng món trong ảnh 90 px là Claude tạm đặt để so; chủ dự án chọn cỡ khi xem B7.

## Không được ghi đè

`b7-vu-khi-story-1`, `b7-nhan-vat-1` đến `b7-nhan-vat-3`, `b6-rig-mem-1` và [danh sách bản 291](291-claude-duyet-rig.md#không-được-ghi-đè). Không sửa truyện hay catalog. Không gắn vũ khí vào tay ở lượt này. Không commit hay `ship` hình, không tự duyệt.

## Xong thì

Giao lại Claude kèm kết quả từng tiêu chí. Claude kiểm B7 trong bản game tạm và kiểm bảy món, rồi mời chủ dự án duyệt nhân vật, [tỉ lệ đầu](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-3/ti-le.png), cỡ vũ khí và chọn một trong hai cây thương. Ba chiêu R và [50 nhân vật story](../nhan-vat-theo-ma.md) giữ nguyên điều kiện trong bảng.
