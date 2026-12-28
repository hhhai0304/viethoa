# Fire Emblem: Fortune's Weave — Việt hóa v1.0.6

Bản sửa lỗi **tràn khung** cho **Fire Emblem: Fortune's Weave** (bản recomp
`fefw-recomp`, PC và Steam Deck/handheld Bazzite). Chỉ thay phần chữ và font; không sửa
tệp nào của game.

## Có gì mới trong v1.0.6

- **Sửa tận gốc lỗi tràn khung hội thoại.** Trước đây mỗi tệp chỉ có một bề rộng khung
  ước lượng theo dòng tiếng Anh dài nhất trong cả tệp, nên các tệp trộn hội thoại ngắn
  với bảng mô tả rộng (SubQuest, Quest, Item, Skill, Tutorial, Roster…) bị ước lượng khung
  rộng gấp 2–5 lần — dòng hội thoại không được ngắt và tràn ra ngoài khung (ví dụ câu của
  Dietrich trong SubQuest).
- **Ngắt dòng lại theo đúng khung của từng loại ô** (5.534 dòng): hội thoại 2 dòng dùng
  đúng bề rộng khung hội thoại, hội thoại nhiều dòng/bảng mô tả dùng khung tương ứng, giữ
  nguyên mọi mã điều khiển và tag.
- **Giảm nhẹ cỡ chữ còn 92%** (vẫn lớn hơn ~11% so với bản vá gốc trước đây) và **viết gọn
  1.368 dòng còn quá dài** so với khung, có kiểm tra tự động: giữ nguyên tên riêng, thuật
  ngữ tiếng Anh, số liệu, tag, đại từ xưng hô và cấu trúc câu.
- 26 dòng đặc biệt (kết thúc nhân vật nhiều đoạn, Obelisk How-to-play, kịch trường, mô tả
  kỹ năng có placeholder) được ngắt dòng theo đoạn hoặc viết gọn thủ công.
- Kiểm tra lại toàn bộ 71.149 dòng có chữ: **không còn dòng nào vượt bề rộng khung hoặc
  quá số dòng**; kiểm tra cấu trúc không phát sinh lỗi mới (giữ nguyên 99,95%).
- So với v1.0.5: 6.923 dòng thay đổi trên 523 tệp văn bản + 7 tệp font; chữ ký màn hình
  tiêu đề, `README` và `TECHNICAL` cập nhật lên `v1.0.6`.

## Cài đặt

**PC (Windows)** — bản recomp:
1. Tải `FEFW.Viet.Hoa.v1.0.6.zip` (~17,2 MB), giải nén.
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
