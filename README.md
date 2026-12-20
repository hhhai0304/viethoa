# Việt Hóa — bản dịch tiếng Việt cho game PC

Trang phát hành các bản Việt hóa do mình làm: patch cài tự động, bộ tệp chép đè,
hoặc bộ mod tuỳ theo từng game — không phải game nào cũng cùng một cách cài.

**Website:** https://hhhai0304.github.io/viethoa/

## Bản Việt hóa hiện có

| Game | Nền tảng | Phiên bản | Cài bằng |
|---|---|---|---|
| [Temtem](https://hhhai0304.github.io/viethoa/temtem/) | PC (Windows, Steam Deck/Linux) | v1.0.2 | `install.bat` / `install.sh` |
| [NEO: The World Ends with You](https://hhhai0304.github.io/viethoa/neo-twewy/) | PC (Windows, Steam Deck) | v1.0.1 | chép đè tệp dữ liệu |
| [Fae Tactics](https://hhhai0304.github.io/viethoa/faetactics/) | PC (Windows) | v1.0.0 | `py -3 install.py` |
| [Fire Emblem: Fortune's Weave](https://hhhai0304.github.io/viethoa/fefw/) | bản recomp PC (Windows, Steam Deck) | v1.0.0 | chép thư mục vào `mods/` |
| [Unicorn Overlord](https://hhhai0304.github.io/viethoa/unicornoverlord/) | bản recomp PC (ASIA 1.05) | v1.0.0 | `py -3 install.py --game "<thư mục game>"` |

## Cấu trúc repo

```
content/site.json            thông tin chung (domain, repo, donate, tác giả)
content/games/<slug>.json    nội dung từng game — thêm game = thêm 1 file
content/release-assets.json  dung lượng + SHA-256 của tệp phát hành (máy sinh)
static/                      style.css, app.js, ảnh
build.py                      kiểm tra nội dung + render HTML, sitemap, robots, releases.json
tools/sync_release_assets.py  lấy dung lượng/SHA-256 thật từ GitHub release API
tests/test_build.py           regression test (stdlib unittest)
.github/workflows/check.yml   CI: validate + test + chặn output cũ
```

`index.html`, `<slug>/index.html`, `sitemap.xml`, `robots.txt` và `releases.json`
là **output đã commit** — GitHub Pages phục vụ thẳng, không có bước deploy riêng.

## Thêm hoặc sửa một game

```bash
# 1. sửa content/games/<slug>.json
# 2. lấy dung lượng + SHA-256 của tệp phát hành vừa upload
python3 tools/sync_release_assets.py <slug>     # không có <slug> = tất cả game
# 3. build và kiểm tra
python3 build.py
python3 -m unittest discover -s tests
```

`build.py` **từ chối build** khi dữ liệu sai; thông báo lỗi nêu rõ file và field
(ví dụ `content/games/fefw.json: installation.type 'installr' must be one of [...]`).

## Hợp đồng dữ liệu (những field quan trọng)

Mỗi `content/games/<slug>.json` phải khai báo cách cài — không có giá trị mặc
định và không kế thừa từ game khác:

```json
"installation": {
  "type": "installer | file_replacement | mod",
  "host": "PC (Windows và Steam Deck)",
  "ownership": "…",          // tuỳ chọn: thay câu "bạn cần sở hữu game trên Steam"
  "download_intro": "…",     // tuỳ chọn: thay câu mở đầu mục Tải về
  "install_intro": "…",      // tuỳ chọn: thay câu mở đầu mục Hướng dẫn cài
  "update_warning": "…"      // tuỳ chọn: thay cảnh báo khi game cập nhật
}
```

- `type` quyết định toàn bộ câu chữ về cài đặt/gỡ cài và schema `operatingSystem`;
  `host` là nơi gói chạy được. Game không có `steam_url` sẽ không hiện link Steam.
- `install` (key `windows` / `deck` / `linux`) là nội dung từng tab hướng dẫn.
- `assets[].file` là tên file **thật** trong release. Dung lượng và SHA-256 lấy từ
  `content/release-assets.json`; thiếu bản ghi thì build dừng trừ khi asset được
  đánh dấu `"pending": true`.
- `changelog[0].version` phải bằng `version` — trang không được khoe bản mới hơn
  lịch sử thay đổi.
- `screens[].alt` là bắt buộc, và `screens[].src` phải tồn tại trên đĩa.

`releases.json` (máy sinh) là manifest: phiên bản, build game tương thích, ngày,
URL trang/wiki, và từng tệp kèm dung lượng + SHA-256. Dùng nó thay vì chép tay
phiên bản sang wiki hay bài đăng khác.

## Nguyên tắc

- Bản dịch miễn phí, không bán, không kèm file game gốc.
- Không hứa những gì chưa kiểm chứng: dung lượng, checksum, tên file và build
  tương thích đều lấy từ tệp phát hành thật.
- Tên riêng (tên nhân vật, chiêu thức, vật phẩm, địa danh) giữ nguyên tiếng Anh.
- Mỗi bản phát hành có chữ ký `Việt hóa bởi viethoa.haiho.net` trong game.

## Gỡ cài

Tuỳ cách cài, ghi ở mục "Gỡ cài đặt" của từng trang game. Với bản patch/chép đè:

Steam → chuột phải game → Properties → Installed Files → **Verify integrity of
game files**. Không cần công cụ.

## Bản quyền

Phần dịch thuật thuộc về tác giả. Game và tài nguyên gốc thuộc về nhà phát hành;
vui lòng mua game để ủng hộ họ.
