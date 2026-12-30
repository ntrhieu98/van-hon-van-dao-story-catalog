# Bảng trang bị B5

[Mở bản thử cục bộ](../../assets/imagegen/sheets/characters/ban-thu/b5-vien-29/index.html) bằng trình duyệt. File chứa sẵn ảnh và chạy ngoại tuyến. Dữ liệu minh họa chỉ tồn tại trong phiên.

## Dựng lại

Chạy từ gốc catalog với Node 24+, Chrome và uv. Cần các ảnh thử chưa đưa lên Git trong [prepare.py](prepare.py), gồm bộ B5 Thanh Phong, B5 Bút trung, icons.png và nền world-v3. Có thể bỏ bước đầu nếu đã có WebP.

```sh
uv run --with playwright python tools/equipment-preview/prepare.py
node tools/equipment-preview/build.mjs
node --test tools/equipment-preview/test.ts
uv run --with playwright python tools/equipment-preview/test_ui.py
```

## Quy ước

- [equipment.ts](equipment.ts) định nghĩa Item, EquippedSlots, equip, totals và resolveRenderLayers. Dùng emptySlots() rồi equip(slots, tên ô, vật phẩm hoặc null). Mỗi lần gọi trả bản mới. Hai ô ring1 và ring2 nhận ring, kiểm trùng instanceId. Đai trang trí thuộc robe. Belt chỉ cộng chỉ số.
- Icon dùng `icons/{loại}/{itemId}.webp`. Hai ô nhẫn dùng chung thư mục ring. Thiếu icon dùng mẫu đầu cùng loại. Lớp hình dùng `parts/{slot}/{itemId}/{pose}.webp`. Bắt buộc có body/default và robe/default cho cả hai dáng. Khung 800 × 1080, gốc chân (400, 1000).
- resolveRenderLayers(equipped) dựa trên cờ visual. Truyền thêm {available, state, effects} như [app.js](app.js) để kiểm tập đường dẫn đã giải mã. Thiếu robe dùng bộ mặc định, thiếu back hay headwear thì ẩn, thiếu weapon thì về tay không. Lớp ẩn có path bằng null. Thứ tự cố định back → body → robe → headwear → weapon → vfx.
- vfx/idle, vfx/cultivation và vfx/combat là khóa hiệu ứng Canvas. Ánh viền tùy chọn được áp khi vẽ vũ khí. Bóng tiếp đất vẽ trước các lớp. Bật tắt độc lập với hào quang.
- [assets.js](assets.js) cắt lớp từ hai hình B5 góc ¾. a-3q là tay thả tự nhiên gần dáng A, ready-3q là dáng cầm. Mặt nạ bàn tay khoét lớp vũ khí tại ngón. Mẫu thử hai màu áo chỉ dùng được với đường cắt hiện tại. Thân chưa có phần giải phẫu khuất dưới áo. Cần vẽ riêng khi thay phom áo, tóc, góc hoặc khung chuyển động.

## B6 · Bản vẽ lại 12 ô

[Mở demo B6](../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/index.html). Dùng bốn sheet PNG cùng lớp ngón grip.png từ B5 và nền scene.webp của B5. Các lệnh này chỉ ghi vào thư mục thử B6.

```sh
uv run --with playwright python tools/equipment-preview/prepare-b6.py
node tools/equipment-preview/build.mjs --b6
uv run --with playwright python tools/equipment-preview/test_ui.py --b6
uv run --with playwright python tools/equipment-preview/proof-b6.py
```

Bước cuối dùng Swift và ImageIO trên macOS để đóng GIF. B6 dùng body/default khi mặc đồ tập, body/covered khi có áo ngoài. Phần áo gồm cả tay áo và phần tóc dài dưới đường vai. Lớp grip vẽ sau ánh viền của weapon. Hai khóa dáng dùng chung thân tĩnh, tay nắm thay đổi theo món. Xem [b6.js](b6.js) để tra điểm gắn và kích thước. Bộ B5 cũ giữ nguyên trong thư mục riêng.
