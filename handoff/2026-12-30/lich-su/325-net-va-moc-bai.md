# Vẽ nét ba làng và thử mốc cho bãi săn · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

[#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56) · [Bản Codex giao](324-kiem-bai-san.md) · [Bảng việc](../../README.md#việc-và-trạng-thái)

Bãi săn, túi đồ và thay trang bị **đạt** sau khi Claude sửa sáu chỗ bằng script. Còn hai việc phải vẽ, đều làm trong [30-bai-san-2](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/index.html).

## Việc 1: vẽ nét một mảng cho mỗi làng

Việc này còn nguyên từ [bản 323](323-net-lien-vung.md): Chiêu Kinh, Thiên Phong Sơn và Huyết Nham Hiệp vẫn mờ cạnh nhân vật. Vùng cắt, ảnh đính kèm, prompt và cách ghép theo [bản 321](321-net-ba-vung.md#việc-cần-làm-vẽ-nét-một-mảng-cho-mỗi-vùng). Chỉ đổi **nơi làm**: `30-bai-san-2` thay cho `30-lien-vung-2`. Ba tệp `map.webp` ở hai thư mục đang giống hệt nhau.

- [ ] Mỗi mảng rộng ít nhất 1.536 px thật, không phải phóng từ ảnh nhỏ.
- [ ] Nhà, bia, hình khắc và mép đường lệch không quá 4 px gốc. Đi qua bốn mép không thấy vết nối hay đổi màu.
- [ ] Có ảnh trước và sau ở điểm xuất phát của từng làng, cỡ 1920×1080 và 390×844.
- [ ] Trong làng: đi tới đủ 53 mốc, nói chuyện đủ 41 NPC, qua đủ 10 chiều cổng, trang không báo lỗi.

Mảng nào lệch bố cục thì vẽ lại tối đa hai lần; vẫn lệch thì ghi rõ và giao lại Claude.

## Việc 2: ba vật mốc cho Tuyết Nguyên

**Lỗi (Studio câu 7, 8):** bãi săn trống hoàn toàn. Bản đồ có tên Bãi phía tây, Bãi phía nam và Lãnh địa boss, nhưng tới nơi không thấy gì khác nhau. [Ảnh bốn bãi](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/kiem/nen-truoc-sau.jpg), hàng dưới là nền mới.

Chỉ làm **Sương Khẩu** trước. Đạt thì mới vẽ ba bãi còn lại.

| Tệp | Đặt chân vật tại (x, y) | Cao trong tranh | Thay `{...}` bằng |
|---|---|---:|---|
| `fields/moc/tuyet-tay.png` | 300, 425 | 230 | `a snow-capped cluster of three grey-blue boulders with one wind-bent dead pine` |
| `fields/moc/tuyet-nam.png` | 735, 715 | 150 | `an abandoned wooden sled half buried in snow, torn rope and two broken crates` |
| `fields/moc/tuyet-boss.png` | 1330, 385 | 280 | `two cracked ancient stone pillars and a fallen lintel, frost on the carvings, faint cold blue glow in the cracks` |

**Ảnh cần đính kèm:** [nền làng Sương Khẩu](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/scene/3.webp) làm mẫu nét và góc nhìn, rồi [nền Tuyết Nguyên](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/fields/goc/tuyet.png) làm mẫu màu.

**Prompt chung:** `One game map prop on a flat pure magenta background: {...}. Match the first image for brush finish, outline weight, light from the upper left and the high 2.5D camera angle. Match the second image for snow color. Crisp painted xianxia game asset, clear silhouette, full object in frame with a small patch of snow at its base. No ground plane, no cast shadow, no people, no text, no blur.`

Xuất PNG nền trong, cao ít nhất 768 px. Đưa vào `actors` của `village.js` như NPC, để người đi trước và sau vật đúng lớp. Vẽ bóng bằng cùng hàm `shadow` như cây thông trong `light.js`. Đứng gần vật, người và quái không được bị che hẳn.

- [ ] Ba vật nhận ra ngay ở cỡ trong game, cùng nét và màu với nền, chân vật không nổi.
- [ ] Đi vòng quanh từng vật: trước và sau đúng lớp, vẫn thấy người.
- [ ] Vẫn hạ được đủ 12 mục tiêu và đi được mọi cổng của bãi; vòng cảnh báo của boss luôn nằm trên vật.
- [ ] Có ảnh 1280×720, 390×844, 844×390 và prompt đã dùng ở `fields/moc/prompt.txt`.

Xong cả hai việc thì làm clip và ZIP mới của `30-bai-san-2`. Claude đã bỏ clip, GIF, ZIP và ảnh cũ khỏi bản này vì không còn khớp.

## Claude đã sửa trong `30-bai-san-2`

| Lỗi trong `30-bai-san` | Đã sửa |
|---|---|
| Nền bãi là tranh 1.672 px phóng ba lần: nhòe, bông hoa to gần bằng đầu người | Ghép lại từ chính bốn tranh đó ở đúng cỡ nét vẽ, 4992×2835, bằng `fields/ghep.py`. Tranh gốc ở `fields/goc/` |
| Tử Vân Bào loang lổ màu tím nhạt, icon lại tím đậm | Tím đậm viền vàng như icon |
| Bạch Vân Bào viền xanh dương, icon viền lục | Viền lục như icon |
| Phi Kiếm đeo lưng dài quá, mũi thò xuống dưới chân khi chạy và bắn cung | Thu ngắn còn 0,6. Hai hướng đều hết thò |
| Đồ đeo lưng tự mờ đi lúc bắn cung | Giữ rõ như các động tác khác |
| Bảng nút che tên cổng ở màn dọc và ngang | Bảng nút, bản đồ nhỏ mờ đi khi che tên cổng, trong cả làng và bãi |

[Trang bị sau khi sửa, hai hướng](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/kiem/trang-bi.jpg) · [Cổng ở màn ngang](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/kiem/cong-ngang.jpg)

## Kết quả kiểm

Chạy thật trong Chrome ẩn, không lỗi trang.

| Studio review | Kết quả |
|---|---|
| 4, 6, 9 | **Đạt** cho bản thử, sau khi sửa. Đã phóng 3 lần xem đủ các dáng của hai áo khi quay phải, sáu dáng chính khi quay trái. Mũ theo đúng đầu khi cúi và ngồi, cánh lật trái đúng |
| 10, 11 | **Đạt.** Sáu chiêu, hai hướng, lúc lấy đà, đỉnh và tan, trên nền tuyết và cỏ. Đánh xong tự về vũ khí đã chọn. Vòng cảnh báo của bốn boss rõ ở ba cỡ màn hình |
| 7, 8 | **Chưa đạt:** ba làng mờ (việc 1), bãi trống (việc 2) |
| Chức năng | Mười chiều cổng ngoài bãi ở 1280×720, 390×844, 844×390; trong làng chỉ chạy lại ở 1280×720. Hạ đủ 12/12 mục tiêu ở Chiêu Kinh, Thiên Phong Sơn và Sương Khẩu, mỗi bãi một cỡ màn hình. Mở túi thì trận đánh dừng, tải lại trang vẫn giữ đồ |

**Ghi lại, chưa sửa:**

- Hai áo chỉ khác màu, chưa có phom riêng như icon có giáp vai. Chờ [mẫu nhân vật được duyệt](319-moi-duyet-tong.md#tám-món-cần-chọn), đừng vẽ lúc này.
- Cánh là một hình cứng, chưa vỗ hay đung đưa. Làm cùng lúc với áo.
- Ngoài bãi, bấm E hoặc mở thẻ NPC là về làng ngay, trận đánh đang dở bị bỏ.

**Chưa kiểm:** điện thoại thật, game thật, ban đêm, nhiều người cùng chơi, cỡ người `?24`, chạy bằng cách kéo và giữ, tốc độ khung hình với nền mới, clip và GIF của Codex.

## Không được ghi đè

`30-bai-san/`, `30-lien-vung/`, `30-lien-vung-2/`, `30-du-canh-bon-vung/`, `30-du-canh-bon-vung-2/`, `30-vfx-tang-3/`, [các bộ nêu ở bản 319](319-moi-duyet-tong.md#sau-khi-bạn-trả-lời), story và bộ đang dùng. Trong `30-bai-san-2` giữ nguyên `wardrobe/`, `bag/`, `encounters.js`, bốn nền `fields/*.webp` và phần làm mờ bảng nút trong `village.js`. Không `ship` hình.

## Xong thì

Giao lại Claude kiểm. Đạt thì Claude gộp bản này vào [tám món đang chờ chủ dự án](319-moi-duyet-tong.md#tám-món-cần-chọn). Chủ dự án có thể trả lời tám món đó bất cứ lúc nào, không cần chờ việc này. Các việc chờ khác giữ nguyên trong [bảng](../../README.md#việc-và-trạng-thái).
