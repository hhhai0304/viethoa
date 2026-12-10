# Fire Emblem: Fortune's Weave — Việt hóa v1.0.0

Bản Việt hóa cho **Fire Emblem: Fortune's Weave** chạy bằng bản recomp `fefw-recomp` (PC và
Steam Deck/handheld Bazzite). Chỉ thay phần chữ và font; không sửa tệp nào của game.

## Có gì trong bản này

- **71.227 dòng / 523 tệp** ngôn ngữ đã soát: hội thoại, nhiệm vụ, mô tả vật phẩm/kỹ năng,
  tutorial, menu, thư viện, bói quẻ…
- **Tên riêng giữ nguyên tiếng Anh**: nhân vật, địa danh, tên lớp, vật phẩm, kỹ năng, chỉ số
  (Atk / Def / Avo / Str / Spd…). 2.742 dòng bảng tên và 4.988 chỗ trong thoại đã được trả lại
  đúng chính tả gốc.
- **Sửa lỗi thuật ngữ của bản dịch trước**: họ từ "Teff" (thực ra là *coffee*) → "cà phê";
  "Salamis" → "Saramis".
- **Bổ sung 97 tệp từng bị bỏ sót** (3.892 dòng), xoá block tiếng Hàn và ký tự lạ còn sót.
- Chấm câu, ngắt dòng theo khung thoại; dấu tiếng Việt hiển thị đầy đủ.
- Chữ ký bản dịch ở màn hình tiêu đề: `Việt hóa bởi viethoa.haiho.net`.

Đo trên 288 dòng mẫu (judge độc lập): nghĩa đúng 85% (12,9% lệch nhẹ, 2,1% sai), độ tự nhiên
4,29/5, giọng nhân vật khớp 97,4%, cấu trúc (tag/placeholder/xuống dòng) đạt 99,95%.

## Cài đặt

**PC (Windows)** — bản recomp:
1. Tải `FEFW.Viet.Hoa.v1.0.0.zip` (~7,6 MB), giải nén.
2. Mở thư mục cài game (nơi có `fefw.exe`) → vào `mods\`.
3. Chép nguyên thư mục `viet-hoa` vào `mods\`.
4. Chạy game; `fefw.log` phải có `mods: viet-hoa: RomFS from …` và `1 RomFS mod(s), 533 files`.

**Steam Deck / handheld (Bazzite)**:
1. Giải nén, chép thư mục `viet-hoa` vào `~/Games/fefw-recomp/mods/`.
2. Mở game, kiểm tra `fefw.log` như trên.

> Đừng để thư mục mod khác cạnh `viet-hoa`: mod nạp theo thứ tự tên và cái xếp sau sẽ đè cái trước.

## Gỡ

Đổi tên `viet-hoa` thành `_viet-hoa` (tiền tố `_` là tắt mod) hoặc xoá hẳn. Không cần khôi phục
tệp game vì bản dịch chỉ nằm trong `mods/`.

## Lưu ý

- Cần bản game có RomFS **tiếng Anh** (`Msg/USen`).
- Bản dịch không kèm dữ liệu game; bạn cần bản dump hợp pháp của mình.
