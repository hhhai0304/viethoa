# Fire Emblem: Fortune's Weave — Việt hóa v1.0.7

Bản chỉnh **độ dễ đọc** sau phản hồi v1.0.6 cho **Fire Emblem: Fortune's Weave** (bản
recomp `fefw-recomp`, PC và Steam Deck/handheld Bazzite). Chỉ thay phần chữ và font;
không sửa tệp nào của game.

## Có gì mới trong v1.0.7

- **Trả lại cỡ chữ và độ giãn chữ như v1.0.5.** Bản v1.0.6 thu nhỏ font còn 92% và làm
  khoảng cách chữ tiếng Việt bị siết thêm (~3%) nên đọc có cảm giác bị ép width. Bản
  v1.0.7 dựng lại font trực tiếp từ font v1.0.5 theo tỉ lệ **đồng nhất 97%**: nét chữ,
  hình dáng và độ giãn chữ giống hệt v1.0.5 — lớn hơn v1.0.6 ~5% và thoáng hơn ~9%.
- **Vẫn không còn tràn khung.** Quy trình ngắt dòng theo đúng khung từng loại ô được chạy
  lại trên bản chữ v1.0.5: 5.590 dòng được ngắt dòng lại, 2.523 dòng quá dài được viết
  gọn (giữ nguyên tên riêng, thuật ngữ tiếng Anh, số liệu, tag, đại từ), 29 dòng nhiều
  đoạn/đặc biệt được xử lý riêng (17 ngắt dòng theo đoạn + 12 viết gọn).
- Kiểm tra lại toàn bộ 71.149 dòng: **0 dòng vượt bề rộng khung hoặc quá số dòng**;
  kiểm tra cấu trúc không phát sinh lỗi mới (giữ nguyên 99,95%).
- So với v1.0.6: toàn bộ 7 tệp font + 523 tệp văn bản thay đổi (do đổi cỡ chữ); chữ ký
  màn hình tiêu đề, `README` và `TECHNICAL` cập nhật lên `v1.0.7`.

## Cài đặt

**PC (Windows)** — bản recomp:
1. Tải `FEFW.Viet.Hoa.v1.0.7.zip` (~18,4 MB), giải nén.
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
- Trang chi tiết: https://hhhai0304.github.io/viethoa/fefw/
