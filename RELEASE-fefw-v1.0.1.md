# Fire Emblem: Fortune's Weave — Việt hóa v1.0.1

Bản cập nhật cho **Fire Emblem: Fortune's Weave** (bản recomp `fefw-recomp`, PC và Steam
Deck/handheld Bazzite). Chỉ thay phần chữ và font; không sửa tệp nào của game.

## Có gì mới trong v1.0.1

- **Thống nhất cách xưng hô trên toàn bộ game** — cả 4 tuyến truyện, camp, support, battle
  và các đoạn hội thoại phụ (1.107 dòng được chỉnh ở 110 tệp):
  - **Cai**: thống nhất `cha/con` với Castor, `mẹ/con` với Aurora (bỏ `bố`/`cháu` lẫn lộn),
    gọi Theodora/Bertrand/Buccar/Orchel/Leda đúng vai; Tialla và Peter dùng `tớ/cậu`
    (riêng support A-rank chuyển sang `em/anh` khi hai bạn thành đôi).
  - **Seodola**: Dyan gọi Theodora là `tỷ tỷ`, Lysander tự xưng `Thần` trước Bệ hạ, thống nhất
    `Người` khi nói về Nữ vương.
  - **Dietrich**: Esmeralda gọi Dietrich là `Darling`, tự xưng `em` với Dietrich và `tôi` với
    Fabio/Mikaela; bỏ các câu lẫn `muội/huynh/thiếp/chàng`.
  - **Ism (Promised One)**: mỗi nhân vật gọi Promised One thống nhất theo support của mình
    (`Ngài`, `Người`, `ngươi` hoặc `cậu`), bỏ chuyện lẫn từ trong cùng một đoạn thoại.
- Sửa thêm các câu lẫn `ta/tôi`, `huynh/muội`, `Ngài/Người` rải rác trong hội thoại chính,
  camp và battle.
- Chữ ký ở màn hình tiêu đề và trong `README` cập nhật thành `v1.0.1`.
- Kiểm tra chéo 1.107 dòng sửa xưng hô đều khớp bản đã phát hành và pass gate cấu trúc;
  các tệp còn lại giữ nguyên như v1.0.0.

## Cài đặt

**PC (Windows)** — bản recomp:
1. Tải `FEFW.Viet.Hoa.v1.0.1.zip` (~7,6 MB), giải nén.
2. Mở thư mục cài game (nơi có `fefw.exe`) → vào `mods\`.
3. Chép nguyên thư mục `viet-hoa` vào `mods\`.
4. Chạy game; `fefw.log` phải có `mods: viet-hoa: RomFS from …` và `1 RomFS mod(s), 533 files`.

**Steam Deck / handheld (Bazzite)**:
1. Giải nén, chép thư mục `viet-hoa` vào thư mục `mods/` của bản cài `fefw-recomp`
   (ví dụ `~/Games/Recomp Library/fefw-recomp/mods/` hoặc `~/Games/fefw-recomp/mods/`).
2. Mở game, kiểm tra `fefw.log` như trên.

Nếu đang dùng v1.0.0, chỉ cần **chép đè toàn bộ thư mục `viet-hoa`** bằng thư mục mới (không
để lại bản backup cạnh nó trong `mods/` — mod nạp theo thứ tự tên và bản sau sẽ đè bản trước).
Save không bị ảnh hưởng.

## Gỡ

Đổi tên `viet-hoa` thành `_viet-hoa` (tiền tố `_` là tắt mod) hoặc xoá hẳn. Không cần khôi
phục tệp game vì bản dịch chỉ nằm trong `mods/`.

## Lưu ý

- Cần bản game có RomFS **tiếng Anh** (`Msg/USen`).
- Bản dịch không kèm dữ liệu game; bạn cần bản dump hợp pháp của mình.
- Trang chi tiết: https://viethoa.haiho.net/fefw/
