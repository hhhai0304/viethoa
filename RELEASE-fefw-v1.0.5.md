# Fire Emblem: Fortune's Weave — Việt hóa v1.0.5

Bản bổ sung cho **Fire Emblem: Fortune's Weave** (bản recomp `fefw-recomp`, PC và Steam
Deck/handheld Bazzite), rà soát các lỗi cùng loại với phản hồi ở v1.0.4. Chỉ thay phần chữ và
font; không sửa tệp nào của game.

## Có gì mới trong v1.0.5

- **Quét toàn bộ mô tả địa điểm trên bản đồ (`Spot`)**: ngoài trạm East Amalthea, còn **131
  mô tả** khác dài quá khung tooltip 2 dòng (bị cắt dòng thứ 3). Toàn bộ đã được viết gọn
  lại còn đúng **2 dòng**, mỗi dòng nằm gọn trong khung (kể cả sau khi font nhỏ được tăng).
- **Gộp dòng thừa ở các bảng tiêu đề / tên một dòng**: `BattleTitle` (12 dòng),
  `Chapter` (2 dòng), `Person` (3 dòng) không còn bị ngắt dòng giữa tiêu đề.
- Kiểm tra lại toàn bộ dòng có mã điều khiển: không còn dòng nào vượt khung; các nhãn mục
  tiêu `SUP_*`, font `__System_Small` lớn hơn và chữ ký `Nhấn giữ để bỏ qua · viethoa.haiho.net`
  từ v1.0.4 vẫn được giữ nguyên.
- Chữ ký màn hình tiêu đề, `README` và `TECHNICAL` cập nhật lên `v1.0.5`.
- So với v1.0.4, **5 tệp văn bản** thay đổi (`Spot`, `BattleTitle`, `Chapter`, `Person`,
  `System`); các tệp và font còn lại giữ nguyên.

## Cài đặt

**PC (Windows)** — bản recomp:
1. Tải `FEFW.Viet.Hoa.v1.0.5.zip` (~16,3 MB), giải nén.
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
