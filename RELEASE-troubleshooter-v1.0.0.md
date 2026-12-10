# TROUBLESHOOTER: Abandoned Children — Việt hóa v1.0.0

Bản Việt hóa đầu tiên cho **TROUBLESHOOTER: Abandoned Children** (Steam PC, appid 470310, build
27224975), dịch từ bản tiếng Anh chính thức của game.

## Thay đổi

- **46.645 dòng** đã dịch: toàn bộ hội thoại, vụ án, thư từ, mô tả kỹ năng/vật phẩm, help và giao diện.
- **6.860 dòng** giữ nguyên tiếng Anh theo đúng quy ước: tên nhân vật, công ty, băng đảng, địa danh,
  tên skill/mastery/vật phẩm và chỉ số (HP, SP, ATK, DEF, EXP, Mb) — để tra wiki và nói chuyện với
  cộng đồng quốc tế không lệch thuật ngữ.
- Placeholder (`$CompanyName$`, `$Value$`…), mã màu của game (`[colour='…']`) và số dòng được giữ
  nguyên từng ký tự; đã kiểm tra tự động trên cả 46.645 dòng, 0 lỗi.
- Credit Việt hóa hiện ở góc màn hình tiêu đề: `Việt hóa viethoa.haiho.net: <ngày cập nhật>`.

## Cài đặt

Gói này là **patcher**, không chứa tệp game nào. Cần Python 3.9+ trên máy.

1. Thoát game và Steam.
2. Giải nén, mở terminal tại thư mục vừa giải nén:

   ```
   py -3 install.py
   ```

   Installer tự tìm thư mục game qua Steam, kiểm tra đúng bản dựng, sao lưu hai tệp gốc vào
   `backup/` rồi ghi bản dịch.

   Game ở ổ khác: `py -3 install.py --game "D:\SteamLibrary\steamapps\common\Troubleshooter"`
3. Chạy game từ Steam, để ngôn ngữ **English**.

Gỡ cài: `py -3 install.py --restore`, hoặc Steam → Properties → Installed Files → Verify integrity.

## Kỹ thuật đáng chú ý

- Game không phải Unity mà là engine Ogre3D + CEGUI (ProtoLion). Toàn bộ chữ nằm trong **từ điển
  văn bản của engine**: `Dictionary/<lang>/dic_{keyword,text}.dic`, key là câu tiếng Hàn, giá trị là
  bản dịch. Vì vậy bản Việt hóa **không sửa exe, không đóng gói lại asset, không thêm font** — chỉ
  ghi lại hai tệp văn bản.
- Hai tệp đánh số dòng độc lập (`#4` có ở cả hai), nên danh tính một dòng là cặp `(file, id)`; dùng
  riêng số id sẽ làm câu này đè lên câu kia.
- Font: CEGUI + FreeType dùng font sẵn có của game, đã phủ đủ dấu tiếng Việt — kiểm tra trên màn
  hình thật, không phải suy đoán.
- Installer từ chối ghi nếu bộ id trong từ điển của bạn không khớp bản dịch (game đã update).

## Đã kiểm tra

- 52.505 dòng nguồn đối chiếu từng dòng với bản tiếng Anh; 46.645 dòng dịch qua validator cấu trúc,
  0 lỗi còn lại.
- Chạy thật trên Steam: title menu (`Ngoại tuyến`, `Tiếp Tục`, `Tùy Chọn`…), hội thoại, lựa chọn hội
  thoại, nhật ký hội thoại — dấu hiển thị đúng, không cắt chữ.
- Installer đã test end-to-end trên bản copy: kết quả trùng byte với bản build, `--restore` trả lại
  đúng hash gốc.

## Ghi chú

- Chỉ ô **English** được dịch. Chọn Korean/Japanese/Chinese sẽ thấy bản gốc của ngôn ngữ đó.
- Bản dịch thay dữ liệu văn bản phía client; game có chế độ online, bạn tự cân nhắc rủi ro.

Báo lỗi: mở issue trên repo `hhhai0304/viethoa`, kèm ảnh màn hình và câu chữ sai.
