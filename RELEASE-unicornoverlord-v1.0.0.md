# Unicorn Overlord — Việt hóa v1.0.0 (bản recomp PC, ASIA 1.05)

Bản phát hành đầu tiên của gói Việt hóa **Unicorn Overlord** cho bản recomp PC
(`uo-pc-recomp`, dump ASIA 1.05, title `010054B01AD92000`, build `262144`).
Gói dựa trên bản Việt hóa cộng đồng cũ (`UnicornPatch.CPK` giữ nguyên), sửa lại
`Unicorn_US.CPK` và đóng gói thành installer overlay RomFS.

## Có gì trong v1.0.0

- **Chữ ký chính thức** `Việt hóa bởi viethoa.haiho.net · v1.0.0 · build 262144`
  hiện ở màn hình cảnh báo khởi động (mỗi lần mở game), credit mở đầu và staff roll.
- **Xoá watermark/credit của nhóm cũ** trong `UcScriptMsgConv`; khôi phục các dòng
  credit gốc (ATLUS, BASISCAPE, VANILLAWARE).
- **Sửa nhãn menu bị lỗi mã hoá** ở màn hình tiêu đề/hệ thống: Trò Chơi Mới, Tùy Chọn,
  Thư Viện, Kho Lưu Trữ Fevrith, Danh Sách Lớp, Hệ Thống, Giấy Phép, Ghi Công,
  Phần Bổ Sung, Tạm Dừng, Điểm Số, Kết Quả Màn Chơi, Giới Hạn Thời Gian, Sát Thương...
- **Bổ sung phần còn tiếng Anh**: dịch 103 thành tích (`UcTrophyList`) và 101 dòng
  tiêu đề nhiệm vụ/bản đồ (`UcQuestList`).
- **Dọn lỗi kỹ thuật**: xoá ký tự CJK/zero-width còn sót, sửa markup `#c(...)`/`^name^`
  và một thẻ `#(37)` bị đứt ở 10 bảng FMS.
- **Installer**: tự kiểm tra hash `uo.exe` ASIA 1.05, sao lưu `uo.exe`, `uo.ini`,
  `uo-install.json` vào `.vh-backup\`, vá 1 byte tại `0x79EDD` (07 → 01) để nhánh
  tiếng Anh nạp `Unicorn_US.CPK`, chép overlay vào `romfs-mods\VH-UnicornOverlord\`
  và bật `ROMFS_MODS`/`lang = en-US` trong `uo.ini`. Chạy lại lần hai sẽ báo đã cài.

## Cài đặt

1. Đóng game.
2. Tải `UnicornOverlord.Viet.Hoa.v1.0.0.7z` (khoảng 187 MB) và giải nén (Windows 11
   mở `.7z` sẵn, hoặc dùng 7-Zip).
3. Mở PowerShell/cmd tại thư mục vừa giải nén:

   ```powershell
   py -3 install.py --game "F:\Recomps\unicorn-overlord-recomp"
   ```

   Thay đường dẫn bằng thư mục cài `uo-pc-recomp` của bạn (nơi có `uo.exe`).
4. Chạy game. Màn hình cảnh báo khởi động sẽ có dòng chữ ký
   `Việt hóa bởi viethoa.haiho.net · v1.0.0 · build 262144`.

Nếu Setup/Update của bản recomp rebuild `uo.exe`, hãy chạy lại installer (hoặc
`--overlay-only` nếu `uo.exe` đã khác bản gốc).

## Gỡ cài đặt

```powershell
py -3 install.py --restore --game "F:\Recomps\unicorn-overlord-recomp"
```

Lệnh này khôi phục 3 tệp gốc từ `.vh-backup\` và xoá
`romfs-mods\VH-UnicornOverlord`. Save và `profile/` không bị ảnh hưởng.

## Đã kiểm chứng

- `build_pack.py`: 5/5 gate OK (parse 32 FMS, 4 chỗ chứa chữ ký, 0 watermark cũ,
  encode/decode round-trip, hash xuất bản).
- `qa_translations.py`: 32 tệp / 517.298 dòng (49.963 dòng có chữ), **0 lỗi BAD**;
  các cảnh báo phiên bản nguồn và dòng trống cũ được ghi đầy đủ trong báo cáo QA.
- Boot thử trên `F:\Recomps\unicorn-overlord-recomp`: overlay nạp `Unicorn_US.CPK`
  (1 tệp thêm mới) + `UnicornPatch.CPK`, `boot: passed`, ảnh chụp màn hình khởi động
  hiển thị dòng chữ ký không bị cắt.
- Judge độc lập (deepseek-v4-pro, 5.670 dòng gồm toàn bộ dòng bị QA đánh dấu và mẫu
  10%): 4.038 OK / 983 SUSPECT / 649 BAD; điểm trung bình nghĩa 3,85, tự nhiên 4,08,
  thuật ngữ 4,71, giọng nhân vật 3,85. Phần lớn BAD đến từ việc bản dịch cũ theo bản
  địa hoá tiếng Anh chính thức trong khi judge đối chiếu văn bản tiếng Nhật (khác
  cách chia câu), không phải lỗi hiển thị; các lỗi cơ học đã sửa trước khi phát hành.

## Lưu ý

- Bản này chỉ dành cho **bản recomp PC** dựng từ dump ASIA 1.05; chưa kiểm chứng lại
  LayeredFS trên Switch thật.
- Gói không chứa hướng dẫn tải game; bạn cần bản dump hợp pháp của mình.
- Một số tên riêng Tây Âu có dấu trong bản dịch cũ hiển thị theo bộ ký tự font của
  bản vá cũ (ví dụ `Kầthchen`); chưa thay đổi trong v1.0.0.
- Báo lỗi: https://github.com/hhhai0304/viethoa/issues — trang chi tiết:
  https://viethoa.haiho.net/unicornoverlord/
