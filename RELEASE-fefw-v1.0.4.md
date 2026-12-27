# Fire Emblem: Fortune's Weave — Việt hóa v1.0.4

Bản sửa lỗi cho **Fire Emblem: Fortune's Weave** (bản recomp `fefw-recomp`, PC và Steam
Deck/handheld Bazzite). Chỉ thay phần chữ và font; không sửa tệp nào của game.

## Có gì mới trong v1.0.4

- **Sửa lỗi tràn ô hội thoại** ở các dòng có mã định dạng/điều khiển inline (ví dụ dòng của
  Esmeralda): thêm bước ngắt dòng có nhận biết control token cho **340 dòng** (hội thoại,
  Guide, thẻ thông tin…), giữ nguyên mọi tag/mã điều khiển theo đúng thứ tự.
- **Sửa mục tiêu (objective) ở HUD bị tràn / chồng dòng**: rút gọn **40 dòng `SUP_*`**
  (trong đó có “Tham gia trận đấu đầu tiên vòng sơ loại Đại hội Anh hùng” → “Đấu trận vòng
  loại đầu tiên”) để vừa đúng một dòng trên thanh HUD, không còn xuống dòng đè lên các chỉ
  số bên dưới.
- **Sửa mô tả trạm bị cắt**: `East Amalthea Posthouse` rút gọn còn 2 dòng
  (“Trạm trung chuyển xe ngựa / đi các nơi phía Đông Dagda.”), vừa khung tooltip bản đồ.
- **Tăng cỡ font vùng “Điều kiện chiến thắng / Điều kiện thất bại”**: font
  `__System_Small` được dựng lại ở mức lớn hơn ~18% (ghép bitmap gốc + glyph tiếng Việt,
  giữ nguyên metrics dòng gốc) nên chữ điều kiện trận đấu dễ đọc hơn trên handheld.
- **Thêm chữ ký vào dòng nhắc bỏ qua**: `Nhấn giữ để bỏ qua` → `Nhấn giữ để bỏ qua ·
  viethoa.haiho.net`.
- Chữ ký màn hình tiêu đề, `README` và `TECHNICAL` cập nhật lên `v1.0.4`.
- So với v1.0.3, **79 trong 523 tệp văn bản** và **1 tệp font** (`__System_Small`) thay đổi;
  các tệp còn lại giữ nguyên.

## Cài đặt

**PC (Windows)** — bản recomp:
1. Tải `FEFW.Viet.Hoa.v1.0.4.zip` (~16,3 MB), giải nén.
2. Mở thư mục cài game (nơi có `fefw.exe`) → vào `mods\`.
3. Chép nguyên thư mục `viet-hoa` vào `mods\`.
4. Chạy game; `fefw.log` phải có `mods: viet-hoa: RomFS from …` và `1 RomFS mod(s), 533 files`.

**Steam Deck / handheld (Bazzite)**:
1. Giải nén, chép thư mục `viet-hoa` vào thư mục `mods/` của bản cài `fefw-recomp`
   (ví dụ `~/Games/Recomp Library/fefw-recomp/mods/` hoặc `~/Games/fefw-recomp/mods/`).
2. Mở game, kiểm tra `fefw.log` như trên.

Nếu đang dùng bản cũ, chỉ cần **chép đè toàn bộ thư mục `viet-hoa`** bằng thư mục mới (không
để lại bản backup cạnh nó trong `mods/` — mod nạp theo thứ tự tên và bản sau sẽ đè bản trước).
Save không bị ảnh hưởng.

## Gỡ

Đổi tên `viet-hoa` thành `_viet-hoa` (tiền tố `_` là tắt mod) hoặc xoá hẳn. Không cần khôi
phục tệp game vì bản dịch chỉ nằm trong `mods/`.

## Lưu ý

- Cần bản game có RomFS **tiếng Anh** (`Msg/USen`).
- Bản dịch không kèm dữ liệu game; bạn cần bản dump hợp pháp của mình.
- Trang chi tiết: https://viethoa.haiho.net/fefw/
