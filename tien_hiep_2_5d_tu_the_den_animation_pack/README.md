# Bộ Asset Tham Chiếu Game Tiên Hiệp 2.5D (Tư thế → Animation)

> **Chỉ để tham khảo.** Hướng vẽ theo [AGENTS.md](../AGENTS.md#cách-vẽ-nhân-vật-và-trang-bị); chỗ nào khác nhau thì theo `AGENTS.md`.

Gói này tổng hợp toàn bộ ảnh sheet sạch (21 ảnh PNG, đã loại bỏ 3 bản nháp cũ lỗi của Trượng/Quạt/Thương) cùng file cấu hình và prompt kỹ thuật.

## Cấu trúc thư mục

- `00_concept_pose_va_vfx_tham_khao/` (7 ảnh): Các bản pose đứng ban đầu, character reference sheet Kiếm Tiên, pose cầm bút và 2 cảnh demo VFX trên map phong cách Tiên Nghịch.
- `01_tu_the_afk_mac_dinh/` (1 ảnh): Bảng tư thế đứng AFK / Idle mặc định cho 5 class (Kiếm, Đao, Cung, Trượng, Quạt).
- `02_goc_quay_5_huong_nhat_quan/` (6 ảnh): Bảng nhất quán 5 góc quay (nghiêng trái, 3/4 trái, trực diện, 3/4 phải, nghiêng phải) cho đủ 6 vũ khí (`sword`, `sabre`, `bow`, `staff`, `fan`, `spear`).
- `03_animation_core_states/` (1 ảnh): Bảng 6 trạng thái animation cơ bản (`idle`, `meditate`, `move`, `dash`, `hit`, `die`) trên mẫu Kiếm Khách.
- `04_animation_combat_timeline/` (6 ảnh): Bảng phân pha đòn đánh `attack_1` (Startup → Active → Recovery) + `skill_cast` và timeline VFX event cho đủ 6 vũ khí (đã dùng bản sửa mới nhất cho Trượng, Quạt và Thương).
- `05_config_va_tai_lieu/`:
  - `animation.config.json`: Cấu hình FPS, pivot, shared states và `weaponOverrides` hoàn chỉnh cho 6 loại vũ khí.
  - `tien_nghich_palette.json`: Bảng mã HEX map, rim light và VFX theo phong cách Tiên Nghịch.
  - `prompts_va_spec.md`: Tập hợp prompt triển khai trang bị 12 ô, bảng màu, Animation Controller và Character Sheet.

## Bảng timing tham khảo (`attack_1` / `skill_cast`)

| Vũ khí | Tổng `attack_1` | Startup | Active | Recovery (Dash Cancel) | `skill_cast` | Hitbox / Palette |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| Kiếm (`sword`) | 500ms | 120ms | 100ms | 280ms | 800ms | `arc_short` / `sword_ice` (`#5CE1FF`) |
| Đao (`sabre`) | 680ms | 240ms | 120ms | 320ms | 900ms | `arc_heavy` / `blood_aura` (`#E61E2A` + `#19181D`) |
| Cung (`bow`) | 600ms | 240ms | 60ms | 300ms | 850ms | `projectile_fast` / `arrow_ice` (`#5CE1FF`) |
| Trượng (`staff`) | 700ms | 280ms | 140ms | 280ms | 1000ms | `beam_aoe` / `thunder_purple` (`#A259FF`) |
| Quạt (`fan`) | 500ms | 100ms | 150ms | 250ms | 750ms | `cone_wind` / `ink_jade` (`#2AE8A0` + `#16161C`) |
| Thương (`spear`) | 600ms | 150ms | 120ms | 330ms | 850ms | `line_pierce` / `spear_ice` (`#5CE1FF`) |
