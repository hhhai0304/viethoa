# Fire Emblem: Fortune's Weave — Việt hóa v1.0.3

Bản cập nhật cho **Fire Emblem: Fortune's Weave** (bản recomp `fefw-recomp`, PC và Steam
Deck/handheld Bazzite). Chỉ thay phần chữ và font; không sửa tệp nào của game.

## Có gì mới trong v1.0.3

- **Font chữ được dựng lại đúng kích thước gốc**: 7 font chữ (System, System Small/Large,
  FEFont, FEFont Large, Info, Cyber) được ghép lại từ bitmap gốc của game và glyph tiếng
  Việt, dễ đọc hơn hẳn trên màn hình handheld so với bản v1.0.2 bị thu nhỏ.
- **Sửa lỗi hiển thị hộp thoại/khung chữ**:
  - Không còn dư khoảng trống phía trên hoặc tràn ô ở đáy do metrics dòng bị scale theo font.
  - Ngắt dòng được tính lại theo kích thước font mới, gồm cả các đoạn dài bị rớt dòng
    hoặc tách dòng lẻ / chữ mồ côi (ví dụ dòng “việc vặt”).
- **Rà soát toàn bộ chữ tiếng Anh còn sót trên 523 bảng chữ**:
  - Dịch trọn **174 dòng** từng bị dịch nửa vời rồi dán nguyên phần tiếng Anh phía sau
    (Tips, Tutorial, thông báo Honor, hệ thống, quest, mô tả kỹ năng, câu đố bướm…).
  - Chuẩn hoá **22 dòng** tên tính năng UI còn tiếng Anh: `Adventure Journal` → Sổ tay
    phiêu lưu, `Quest List` → Danh sách nhiệm vụ, `Foresight` → Lời tiên tri dẫn lối,
    `Renown Perks` → Đặc quyền Danh vọng, `Kindness` → hỗ trợ dân chúng, `Deployment Info`
    → Thông tin phái cử, `Deploy`/`Search` → phái đi/thăm dò, sửa lỗi `kỹ kỹ chiến đấu`.
  - Dịch toàn bộ **payload biến thể** còn tiếng Anh (`turn/turns`, `space/spaces`,
    `combat/combats`, `attack/attacks`, `Grants/Inflicts`, participant/ally/battalion/
    blessing/time/use…) và chuẩn hoá lại độ dài header cho đúng chuẩn định dạng.
- **Sửa các lỗi giao diện cụ thể**:
  - Nút màn hình tiêu đề `Tiếp tục từ điểm đã dừng` → `Tiếp tục`, kèm dòng hướng dẫn
    `[Tiếp tục]` tương ứng.
  - Thêm dấu cách trước `(` trong `Tips` / `MouseGuide`.
  - `Search a Dungeon` đã được dịch thành `thám hiểm mê cung`.
  - Chữ ký màn hình tiêu đề và `README`/`TECHNICAL` cập nhật lên `v1.0.3`.
- So với v1.0.2, **453 trong 523 tệp văn bản** và **7 tệp font** có thay đổi; các tệp còn
  lại giữ nguyên. Tên riêng, địa danh, tên lớp, vật phẩm (và một số thuật ngữ kỹ năng) vẫn
  giữ tiếng Anh theo quy ước từ v1.0.0 để tra wiki/build guide không lệch.

## Cài đặt

**PC (Windows)** — bản recomp:
1. Tải `FEFW.Viet.Hoa.v1.0.3.zip` (~15,4 MB), giải nén.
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
