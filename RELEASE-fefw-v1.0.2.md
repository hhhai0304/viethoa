# Fire Emblem: Fortune's Weave — Việt hóa v1.0.2

Bản cập nhật cho **Fire Emblem: Fortune's Weave** (bản recomp `fefw-recomp`, PC và Steam
Deck/handheld Bazzite). Chỉ thay phần chữ và font; không sửa tệp nào của game.

## Có gì mới trong v1.0.2

- **Rà soát cách xưng hô lần hai trên toàn bộ hội thoại** — 52.011 dòng hội thoại (468 gói,
  523 tệp ngôn ngữ) được hai model AI độc lập chấm lại theo vai người nói (chỉ số `ATR1`
  của game) và bản gốc tiếng Nhật:
  - 449 điểm nghi vấn → kiểm chứng độc lập → **85 dòng sửa được áp dụng trên 33 tệp**
    (ví dụ: Cai ↔ Aurora bị đảo `mẹ`/`con`; Peter xưng `Thần`/`thiếu gia` với Cai;
    Ultand tự xưng `em` khi nói về bản thân; Centurio bỏ `lão`/`ta`, dùng `thần`/`Người`
    với Aurora; Theodora và Leda gọi Cai là `em`; Tialla/Peter dùng `tớ/cậu`).
  - Thay các danh xưng bị loại (`Công tử`, `Nương nương`, `Thiếu chủ`) bằng `thiếu gia`,
    `Người`, `Bệ hạ`, … cho đúng vai.
  - Cai → Centurio thống nhất `cháu`/`ngài`; Ultand → Cai thống nhất `chị`/`em`.
- Lớp sửa xưng hô toàn game hiện có **1.259 dòng trên 128 tệp** (so với 1.107 dòng / 110 tệp
  ở v1.0.1).
- Chữ ký màn hình tiêu đề và `README` cập nhật thành `v1.0.2`.
- So với v1.0.1, 44 trong 523 tệp văn bản có thay đổi; các tệp còn lại giữ nguyên.

## Cài đặt

**PC (Windows)** — bản recomp:
1. Tải `FEFW.Viet.Hoa.v1.0.2.zip` (~7,6 MB), giải nén.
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
