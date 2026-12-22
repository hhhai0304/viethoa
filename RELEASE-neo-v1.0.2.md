# NEO: The World Ends with You — Việt hóa v1.0.2

Bản vá font lần hai cho bản Việt hóa **NEO: The World Ends with You** (Steam PC,
build 20270456). Text không đổi so với v1.0.0 — v1.0.2 sửa đúng các font thực sự
vẽ chữ trong game và lỗi ô vuông khoảng trắng của v1.0.1.

## Sửa gì

- v1.0.1 chỉ vá các bản copy `LiberationSans SDF`, nhưng phần lớn ô chữ
  TextMeshPro trong game (2.329 ô dùng NewRodin + 40 ô Comet/ComicReggae/
  CARAT) dùng font ngoài `FOT-NewRodinProN-B SDF`
  (cùng Comet, ComicReggae, CARAT, CookHand, Gospel cho số và tiêu đề). Các font
  FOT stock không có glyph tiếng Việt nên chữ Latin vẽ bằng NewRodin Bold còn chữ
  có dấu rơi về LiberationSans Regular — chữ có dấu mảnh, lệch weight so với chữ
  không dấu. v1.0.2 nạp glyph tiếng Việt vào đủ 6 face FOT: thân chữ lấy từ chính
  glyph stock của từng font, dấu lấy theo đúng độ đậm từng face (Bold/Regular).
- v1.0.1 làm mất các ký tự khoảng trắng (space, NBSP, en/em space…) khi rebuild
  `LiberationSans SDF` nên chữ hiện ô vuông giữa các từ ở các màn dùng font này
  (mô tả vật phẩm, chọn ngôn ngữ…). v1.0.2 khôi phục đủ 15 codepoint khoảng
  trắng — hết ô vuông.
- Khôi phục `FOT-CARATSTD-UB` về đúng font gốc thay vì bị ghi đè bằng Liberation
  ở v1.0.1.
- So với v1.0.1 chỉ thay 2 tệp: `resources.assets` và
  `StreamingAssets/Assets/4484071f.unity3d`; toàn bộ text và các bundle khác
  giữ nguyên.

## Cài đặt

1. Thoát game và Steam.
2. Sao lưu thư mục `NEO The World Ends with You_Data` (hoặc 2 tệp trên).
3. Giải nén `NEO.The.World.Ends.with.You.Viet.Hoa.v1.0.2.zip` vào thư mục cài
   game, chọn Merge / Copy and replace.
4. Chạy game từ Steam.

Nếu đã cài v1.0.1: chỉ cần chép đè 2 tệp trong zip. Không cần làm gì thêm.

## Gỡ cài đặt

Steam → Properties → Installed Files → Verify integrity of game files.

## Đã kiểm tra

- Chạy game thật trên Steam: title, menu chính, xác nhận game mới, chọn ngôn
  ngữ, mô tả vật phẩm (hết ô vuông), hội thoại SNS trong game; không crash,
  không lỗi font.
- Kiểm tra offline 6 font FOT: 0/134 codepoint tiếng Việt bị thiếu; overlay
  `fontqa` 97 cặp/font PASS (trừ 1 cặp `ĩ` biên của CookHand ở x-height 13 px,
  font không được component nào dùng).
- Save gốc không bị thay đổi.
