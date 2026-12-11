#!/usr/bin/env python3
"""Build the static việt-hóa site from content/*.json.

    python3 build.py            # validate, then write index.html, <slug>/index.html,
                                # sitemap.xml, robots.txt, releases.json
    python3 build.py --check     # validate only, write nothing

Output is committed, so GitHub Pages serves it with no CI step. Adding a game is
one JSON file under content/games/ — no template edits.

Nothing about a game's page may be assumed from another game. Everything that
differs between an installer, a plain file replacement and a mod folder lives in
that game's `installation` block, and the page renders only what the block says.

Sizes and SHA-256 come from content/release-assets.json, which is generated from
the GitHub release API by tools/sync_release_assets.py — never typed by hand.

Adding a game:
  1. content/games/<slug>.json  (installation.type + host are required)
  2. python3 tools/sync_release_assets.py <slug>
  3. python3 build.py && python3 -m unittest discover -s tests
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from datetime import date
from html import escape, unescape
from pathlib import Path
from urllib.parse import quote_plus

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content"
STATIC = ROOT / "static"
RELEASE_ASSETS = CONTENT / "release-assets.json"
MANIFEST = ROOT / "releases.json"
MANIFEST_SCHEMA = 1

OS_ORDER = ("windows", "deck", "linux")
OS_LABEL = {"windows": "Windows", "deck": "Steam Deck", "linux": "Linux"}
OS_NAME = {"windows": "Windows", "deck": "Linux (Steam Deck)", "linux": "Linux"}

# Per-installation-kind copy. A page may override any of these in its own
# installation block; it may never inherit another game's text.
INSTALL_TYPES = {
    "installer": {
        "label": "Trình cài",
        "download_intro": "Gói cài chỉ chứa phần chữ tiếng Việt và script cài — không kèm file game.",
        "install_intro": "Installer tự tìm thư mục cài game, kiểm tra đúng phiên bản, sao lưu file gốc "
                         "rồi mới áp bản dịch. Nếu game của bạn khác phiên bản, nó sẽ dừng lại và báo rõ "
                         "thay vì làm hỏng game.",
        "update_warning": "Bản dịch áp lên các file dữ liệu của game. Mỗi lần Steam cập nhật game, các "
                          "file đó bị ghi đè và bản dịch sẽ mất — chạy lại installer là xong (nếu phiên "
                          "bản đã được hỗ trợ).",
    },
    "file_replacement": {
        "label": "Bộ tệp",
        "download_intro": "Gói chỉ chứa file chữ và font đã dịch — không kèm file game.",
        "install_intro": "Bản dịch là chính các file dữ liệu của game: giải nén đè lên thư mục cài, chọn "
                         "<em>Merge</em> / <em>Copy and replace</em> khi được hỏi. Không cần BepInEx, DLL "
                         "hay launch option.",
        "update_warning": "Mỗi lần Steam cập nhật game, các file dữ liệu bị ghi đè và bản dịch sẽ mất — "
                          "giải nén lại gói đã tải sau khi cập nhật (nếu phiên bản game vẫn khớp).",
    },
    "mod": {
        "label": "Bộ mod",
        "download_intro": "Gói chỉ chứa font và file chữ tiếng Việt — không kèm file game.",
        "install_intro": "Đây là mod dạng thư mục: bạn chỉ chép một thư mục vào <code>mods/</code>, không "
                         "sửa file nào trong thư mục cài game.",
        "update_warning": "Mod nằm trong <code>mods/</code> nên cập nhật game không ghi đè nó; nhưng file "
                          "chữ phải khớp phiên bản game — khi game lên build mới, đối chiếu dòng "
                          "<em>khớp game build</em> ở trên trước khi chơi tiếp.",
    },
}

GAME_REQUIRED = ("slug", "name", "platform", "status", "version", "updated", "summary",
                 "intro", "highlights", "naming_policy", "installation", "install",
                 "uninstall", "assets", "release_url")
GAME_OPTIONAL = ("cover", "blurb", "game_build", "appid", "steam_url", "wiki_url", "wiki",
                 "screens", "faq", "changelog", "page_updated")
INSTALLATION_OPTIONAL = ("ownership", "download_intro", "install_intro", "update_warning")
ASSET_FIELDS = ("os", "file", "hint", "pending")
WIKI_FIELDS = ("url", "label", "title", "blurb")
SITE_REQUIRED = ("site_name", "base_url", "author", "tagline", "repo_url")
SITE_OPTIONAL = ("custom_domain", "donate", "google_verification")

SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
VERSION_RE = re.compile(r"^v\d+\.\d+\.\d+$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SHA_RE = re.compile(r"^[0-9a-f]{64}$")
RELEASE_TAG_RE = re.compile(r"^https://github\.com/[\w.-]+/[\w.-]+/releases/tag/[\w.+-]+$")
TAG_RE = re.compile(r"<[^>]+>")

FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    '<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600'
    "&family=Newsreader:opsz,wght@6..72,600;6..72,700&display=swap\" rel=\"stylesheet\">"
)


# --------------------------------------------------------------------------- io

def load(path: Path):
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


def write_output(path: Path, text: str) -> None:
    # Keep generated files byte-identical on Windows and Linux.
    path.write_bytes(text.encode("utf-8"))


def asset_url(name: str) -> str:
    # CSS and JS may be checked out with CRLF, but Pages serves the LF blobs.
    data = (STATIC / name).read_bytes().replace(b"\r\n", b"\n")
    digest = hashlib.sha256(data).hexdigest()[:12]
    return f"static/{name}?v={digest}"


def plain(markup: str) -> str:
    """Strip the little inline HTML the content JSON is allowed to use."""
    return unescape(TAG_RE.sub("", markup)).strip()


def human_size(n: int) -> str:
    # Decimal units: the number must match what the release page and the file
    # managers most people see.
    for unit, div in (("GB", 10 ** 9), ("MB", 10 ** 6), ("KB", 10 ** 3)):
        if n >= div:
            return f"{n / div:.1f}".rstrip("0").rstrip(".").replace(".", ",") + f" {unit}"
    return f"{n} B"


def release_asset_base(release_url: str) -> str:
    if "/releases/tag/" in release_url:
        return release_url.replace("/releases/tag/", "/releases/download/")
    if "/releases/latest" in release_url:
        return release_url.replace("/releases/latest", "/releases/latest/download")
    return ""


def release_tag(release_url: str) -> str:
    return release_url.rsplit("/", 1)[-1] if release_url else ""


# ------------------------------------------------------------------- validation

def _is_str(v) -> bool:
    return isinstance(v, str) and bool(v.strip())


def _check_date(value, where: str, errors: list[str]) -> None:
    if not isinstance(value, str) or not DATE_RE.match(value):
        errors.append(f"{where}: expected a YYYY-MM-DD date, got {value!r}")
        return
    try:
        date.fromisoformat(value)
    except ValueError:
        errors.append(f"{where}: {value!r} is not a real date")


def validate_site(site: dict, errors: list[str]) -> None:
    for key in SITE_REQUIRED:
        if not _is_str(site.get(key)):
            errors.append(f"site.json: missing required string {key!r}")
    for key in site:
        if key not in SITE_REQUIRED + SITE_OPTIONAL:
            errors.append(f"site.json: unknown field {key!r}")

    base = site.get("base_url") or ""
    if not base.startswith("https://"):
        errors.append("site.json: base_url must be an https:// URL")
    if base.endswith("/"):
        errors.append("site.json: base_url must not end with '/'")

    repo = site.get("repo_url") or ""
    if not re.match(r"^https://github\.com/[\w.-]+/[\w.-]+$", repo):
        errors.append("site.json: repo_url must be https://github.com/<owner>/<repo>")

    donate = site.get("donate") or {}
    if donate.get("enabled"):
        for key in ("bank", "account", "holder", "bank_id"):
            if not _is_str(donate.get(key)):
                errors.append(f"site.json: donate.{key} is required when donate.enabled")
    for key in donate:
        if key not in ("enabled", "bank", "account", "holder", "bank_id", "note_template"):
            errors.append(f"site.json: unknown field donate.{key!r}")

    custom = site.get("custom_domain") or ""
    if custom and custom.startswith("http"):
        errors.append("site.json: custom_domain must be a bare hostname")


def validate_game(game: dict, slug_file: str, site: dict, assets: dict,
                  errors: list[str]) -> None:
    where = f"content/games/{slug_file}"

    def err(msg: str) -> None:
        errors.append(f"{where}: {msg}")

    for key in GAME_REQUIRED:
        if key not in game:
            err(f"missing required field {key!r}")
    for key in game:
        if key not in GAME_REQUIRED + GAME_OPTIONAL:
            err(f"unknown field {key!r}")

    slug = game.get("slug")
    if not isinstance(slug, str) or not SLUG_RE.match(slug or ""):
        err(f"slug {slug!r} must match {SLUG_RE.pattern}")
    elif slug != Path(slug_file).stem:
        err(f"slug {slug!r} does not match filename component {Path(slug_file).stem!r}")

    for key in ("name", "platform", "status", "summary", "naming_policy"):
        if key in game and not _is_str(game[key]):
            err(f"{key} must be a non-empty string")

    version = game.get("version", "")
    if not VERSION_RE.match(version or ""):
        err(f"version {version!r} must look like v1.2.3")

    for key in ("updated", "page_updated"):
        if key in game:
            _check_date(game[key], f"{where}: {key}", errors)

    for key in ("intro", "highlights", "uninstall"):
        value = game.get(key)
        if key in game and (not isinstance(value, list) or not value
                            or not all(isinstance(v, str) and v.strip() for v in value)):
            err(f"{key} must be a non-empty list of strings")

    changelog = game.get("changelog")
    if changelog is not None:
        if not isinstance(changelog, list) or not changelog:
            err("changelog must be a non-empty list")
        else:
            seen = set()
            for i, rel in enumerate(changelog):
                if not isinstance(rel, dict) or set(rel) != {"version", "date", "items"}:
                    err(f"changelog[{i}] must have exactly version, date, items")
                    continue
                if not VERSION_RE.match(str(rel["version"])):
                    err(f"changelog[{i}].version {rel['version']!r} must look like v1.2.3")
                if rel["version"] in seen:
                    err(f"changelog: duplicate version {rel['version']!r}")
                seen.add(rel["version"])
                _check_date(rel["date"], f"{where}: changelog[{i}].date", errors)
                if not isinstance(rel["items"], list) or not rel["items"]:
                    err(f"changelog[{i}].items must be a non-empty list")
            if changelog and changelog[0].get("version") != version:
                err(f"changelog[0].version {changelog[0].get('version')!r} must equal "
                    f"version {version!r} (newest entry first)")

    # ---- installation block: the only place a page learns how it is installed
    inst = game.get("installation")
    platforms: list[str] = []
    if not isinstance(inst, dict):
        err("installation must be an object with at least type and host")
    else:
        if inst.get("type") not in INSTALL_TYPES:
            err(f"installation.type {inst.get('type')!r} must be one of "
                f"{sorted(INSTALL_TYPES)}")
        if not _is_str(inst.get("host")):
            err("installation.host is required (e.g. 'PC (Windows và Steam Deck)')")
        for key in inst:
            if key not in ("type", "host") + INSTALLATION_OPTIONAL:
                err(f"unknown field installation.{key!r}")
        for key in INSTALLATION_OPTIONAL:
            if key in inst and not _is_str(inst[key]):
                err(f"installation.{key} must be a non-empty string")

    install = game.get("install")
    if not isinstance(install, dict) or not install:
        err("install must be an object keyed by platform")
    else:
        for key, steps in install.items():
            if key not in OS_ORDER:
                err(f"install.{key} is not a supported platform {OS_ORDER}")
            elif not isinstance(steps, list) or not steps or not all(isinstance(s, str) and s for s in steps):
                err(f"install.{key} must be a non-empty list of strings")
            else:
                platforms.append(key)

    declared_assets = game.get("assets")
    declared: set[tuple] = set()
    if not isinstance(declared_assets, list) or not declared_assets:
        err("assets must be a non-empty list")
    else:
        for i, a in enumerate(declared_assets):
            if not isinstance(a, dict):
                err(f"assets[{i}] must be an object")
                continue
            for key in a:
                if key not in ASSET_FIELDS:
                    err(f"unknown field assets[{i}].{key!r}")
            if a.get("os") not in OS_ORDER:
                err(f"assets[{i}].os must be one of {OS_ORDER}")
            name = a.get("file")
            if not _is_str(name):
                err(f"assets[{i}].file is required")
                continue
            if "/" in name or "\\" in name:
                err(f"assets[{i}].file must be a bare filename, got {name!r}")
            combo = (a.get("os"), name)
            if combo in declared:
                err(f"assets: duplicate {a.get('os')}/{name}")
            declared.add(combo)

            key = f"{slug}/{name}"
            record = assets.get(key)
            if record is None:
                if not a.get("pending"):
                    err(f"assets[{i}] {name!r} has no entry in content/release-assets.json — "
                        f"run: python3 tools/sync_release_assets.py {slug}")
            else:
                if not isinstance(record.get("size"), int) or record["size"] <= 0:
                    err(f"content/release-assets.json: {key} has no positive size")
                if not SHA_RE.match(str(record.get("sha256", ""))):
                    err(f"content/release-assets.json: {key} has no sha256")

    release_url = game.get("release_url", "")
    if not RELEASE_TAG_RE.match(release_url or ""):
        err(f"release_url {release_url!r} must be a github.com releases/tag URL")
    elif declared and not release_asset_base(release_url):
        err("release_url does not yield a download base URL")

    steam_url = game.get("steam_url")
    if steam_url is not None:
        if not _is_str(steam_url) or "store.steampowered.com" not in steam_url:
            err(f"steam_url {steam_url!r} must be a store.steampowered.com URL")
        if "appid" not in game:
            err("appid is required next to steam_url")
    if "appid" in game and not isinstance(game["appid"], int):
        err("appid must be a number")

    wiki_url = game.get("wiki_url")
    wiki = game.get("wiki")
    if wiki is not None:
        if not isinstance(wiki, dict):
            err("wiki must be an object")
        else:
            for key in wiki:
                if key not in WIKI_FIELDS:
                    err(f"unknown field wiki.{key!r}")
            if not _is_str(wiki.get("url")):
                err("wiki.url is required")
            elif wiki_url and wiki_url.rstrip("/") != wiki["url"].rstrip("/"):
                err("wiki_url and wiki.url disagree")
    if wiki_url is not None and not _is_str(wiki_url):
        err("wiki_url must be a non-empty string")

    if "cover" in game and not (ROOT / str(game["cover"])).is_file():
        err(f"cover {game['cover']!r} does not exist")
    screens = game.get("screens")
    if screens is not None:
        if not isinstance(screens, list) or not screens:
            err("screens must be a non-empty list when present")
        else:
            for i, shot in enumerate(screens):
                if not isinstance(shot, dict):
                    err(f"screens[{i}] must be an object")
                    continue
                for extra in shot:
                    if extra not in ("src", "alt", "caption"):
                        err(f"unknown field screens[{i}].{extra!r}")
                src = shot.get("src") or ""
                if not _is_str(src):
                    err(f"screens[{i}].src is required")
                elif not (ROOT / slug / src).resolve().is_file():
                    err(f"screens[{i}].src {src!r} does not exist on disk")
                if not _is_str(shot.get("alt")):
                    err(f"screens[{i}].alt is required (accessibility)")

    faq = game.get("faq")
    if faq is not None:
        if not isinstance(faq, list) or not faq:
            err("faq must be a non-empty list when present")
        else:
            for i, qa in enumerate(faq):
                if not isinstance(qa, dict) or set(qa) != {"q", "a"}:
                    err(f"faq[{i}] must have exactly q and a")
                elif not _is_str(qa["q"]) or not _is_str(qa["a"]):
                    err(f"faq[{i}] q and a must be non-empty strings")


def validate_all(site: dict, games: list[dict], assets: dict, names: list[str]) -> list[str]:
    errors: list[str] = []
    validate_site(site, errors)
    seen_slugs: dict[str, str] = {}
    for game, name in zip(games, names):
        validate_game(game, name, site, assets, errors)
        slug = game.get("slug")
        if slug in seen_slugs:
            errors.append(f"duplicate slug {slug!r} in {seen_slugs[slug]} and {name}")
        seen_slugs[slug] = name
    if not games:
        errors.append("content/games is empty")
    return errors


# ---------------------------------------------------------------------- render

def ui_lang(tag: str) -> str:
    return OS_LABEL.get(tag, tag.title())


def render_tabs(game: dict) -> str:
    steps = game["install"]
    order = [k for k in OS_ORDER if k in steps]
    if not order:
        return ""
    buttons, panes = [], []
    for i, key in enumerate(order):
        on = i == 0
        tid = f"tab-{key}"
        buttons.append(
            f'<button role="tab" type="button" aria-selected="{"true" if on else "false"}" '
            f'aria-controls="{tid}">{escape(ui_lang(key))}</button>'
        )
        items = "".join(f"<li>{s}</li>" for s in steps[key])
        panes.append(f'<div class="tabpane" id="{tid}" role="tabpanel"{"" if on else " hidden"}>'
                     f"<ol>{items}</ol></div>")
    return ('<div class="tabs"><div class="tabbar" role="tablist">'
            + "".join(buttons) + "</div>" + "".join(panes) + "</div>")


def render_downloads(game: dict, assets: dict) -> str:
    """One card per declared artifact, with the published size and SHA-256."""
    base = release_asset_base(game.get("release_url", ""))
    cards = []
    for a in game.get("assets") or []:
        fname = a["file"]
        record = assets.get(f"{game['slug']}/{fname}") or {}
        meta = ""
        if record:
            meta = (f'<div class="digest">'
                    f'<span class="size">{human_size(record["size"])}</span>'
                    f'<code class="sha" title="SHA-256 của tệp phát hành">{record["sha256"]}</code>'
                    f"</div>")
        elif a.get("pending"):
            meta = '<div class="digest"><span class="size">Dung lượng / SHA-256: chưa xác minh</span></div>'
        cards.append(
            f'<a class="card" href="{escape(base)}/{escape(fname)}" rel="noopener">'
            f'<div class="os">{escape(ui_lang(a["os"]))}</div>'
            f'<div class="file">{escape(fname)}</div>'
            f'<div class="hint">{escape(a.get("hint", ""))}</div>'
            f"{meta}</a>"
        )
    return '<div class="dl">' + "".join(cards) + "</div>" if cards else ""


def digest_note() -> str:
    return ('<p class="hint">SHA-256 ở mỗi tệp cho biết tệp bạn tải về trùng khớp đúng bản đã phát '
            "hành — nó xác minh tính toàn vẹn, không tự nó bảo đảm tệp an toàn. Kiểm tra bằng "
            "<code>certutil -hashfile &lt;tệp&gt; SHA256</code> (Windows) hoặc "
            "<code>sha256sum &lt;tệp&gt;</code> (Linux).</p>")


def render_screens(game: dict) -> str:
    shots = game.get("screens") or []
    if not shots:
        return ('<div class="shots"><div class="empty">Ảnh chụp màn hình tiếng Việt trong game '
                "sẽ được cập nhật sau khi bản phát hành lên sóng.</div></div>")
    figs = "".join(
        f'<figure><img src="{escape(s["src"])}" alt="{escape(s["alt"])}" loading="lazy">'
        f'<figcaption>{escape(s.get("caption", ""))}</figcaption></figure>'
        for s in shots
    )
    return f'<div class="shots">{figs}</div>'


def render_faq(game: dict) -> tuple[str, dict | None]:
    faq = game.get("faq") or []
    if not faq:
        return "", None
    # Answers are authored content: the same inline <code>/<strong> the install
    # steps use. The JSON-LD copy must stay plain text.
    html = "".join(
        f"<details><summary>{escape(q['q'])}</summary><p>{q['a']}</p></details>" for q in faq
    )
    schema = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q["q"],
             "acceptedAnswer": {"@type": "Answer", "text": plain(q["a"])}}
            for q in faq
        ],
    }
    return html, schema


def render_changelog(game: dict) -> str:
    entries = []
    for rel in game.get("changelog") or []:
        items = "".join(f"<li>{escape(i)}</li>" for i in rel["items"])
        entries.append(
            f'<div class="cl"><h3>{escape(rel["version"])}</h3>'
            f'<div class="when">{escape(rel["date"])}</div><ul>{items}</ul></div>'
        )
    return "".join(entries)


def donate_dialog(site: dict, game_name: str) -> str:
    d = site.get("donate") or {}
    if not d.get("enabled") or not d.get("account"):
        return ""
    note = (d.get("note_template") or "Viet Hoa {game}").format(game=game_name)
    qr = (f"https://img.vietqr.io/image/{d['bank_id']}-{d['account']}-compact2.png"
          f"?addInfo={quote_plus(note)}&accountName={quote_plus(d['holder'])}")
    return f"""
<dialog id="moi-cafe" class="cafe" aria-labelledby="moi-cafe-h">
  <div class="inner">
    <button type="button" class="close" aria-label="Đóng">&times;</button>
    <h2 id="moi-cafe-h">Mời mình một ly cà phê</h2>
    <p>Bản Việt hóa luôn miễn phí và sẽ luôn miễn phí. Nếu bạn thấy vui khi chơi, một ly cà phê là
    lời cảm ơn rất ấm — chơi hết game và báo lỗi giúp cũng đã là quý lắm rồi.</p>
    <img class="qr" src="{escape(qr)}" alt="Mã QR chuyển khoản" loading="lazy">
    <dl>
      <dt>Ngân hàng</dt><dd>{escape(d['bank'])}</dd>
      <dt>Số tài khoản</dt><dd><code>{escape(d['account'])}</code><button type="button" class="copy" aria-label="Chép số tài khoản" data-copy="{escape(d['account'])}">Chép</button></dd>
      <dt>Chủ tài khoản</dt><dd>{escape(d['holder'])}</dd>
      <dt>Nội dung</dt><dd>{escape(note)}<button type="button" class="copy" aria-label="Chép nội dung chuyển khoản" data-copy="{escape(note)}">Chép</button></dd>
    </dl>
    <p class="copy-status" role="status"></p>
  </div>
</dialog>"""


def cover(game: dict, prefix: str = "") -> str:
    src = game.get("cover")
    if src:
        return f'<img class="keyart" src="{escape(prefix + src)}" alt="">'
    return f'<span class="monogram" aria-hidden="true">{escape(game["name"][:1])}</span>'


def shell(site: dict, *, title: str, description: str, path: str, body: str,
          extra_head: str = "", canonical: str | None = None, depth: int = 0) -> str:
    base = site["base_url"].rstrip("/")
    url = canonical or f"{base}/{path}"
    og_image = f"{base}/static/og-default.png"
    rel = "../" * depth
    return f"""<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
<link rel="canonical" href="{escape(url)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{escape(site['site_name'])}">
<meta property="og:locale" content="vi_VN">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:url" content="{escape(url)}">
<meta property="og:image" content="{escape(og_image)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="color-scheme" content="light dark">
<script>try {{ const t = localStorage.getItem('viethoa-theme'); if (t === 'light' || t === 'dark') document.documentElement.dataset.theme = t; }} catch {{}}</script>
<meta name="application-name" content="{escape(site['site_name'])}">
<link rel="icon" href="{rel}static/favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="{rel}static/favicon.svg">
<link rel="apple-touch-icon" href="{rel}static/apple-touch-icon.png">
{('<meta name="google-site-verification" content="' + site['google_verification'] + '">') if site.get('google_verification') else ''}
{FONTS}
<style>.keyart {{ max-width: 100%; }}</style>
<link rel="stylesheet" href="{rel}{asset_url('style.css')}">
{extra_head}
</head>
<body id="top">
<header class="mast"><div class="wide mast-inner">
  <a class="brand" href="{rel or './'}"><img src="{rel}static/favicon.svg" width="34" height="34" alt="">Việt hóa <span>/ Thư viện game</span></a>
  <label class="theme" hidden><span aria-hidden="true">◐</span><select aria-label="Giao diện">
    <option value="auto">Hệ thống</option><option value="light">Sáng</option><option value="dark">Tối</option>
  </select></label>
</div></header>
{body}
<script src="{rel}{asset_url('app.js')}" defer></script>
<script src="{rel}{asset_url('lightbox.js')}" defer></script>
</body>
</html>
"""


def issue_url(site: dict, game: dict) -> str:
    title = quote_plus(f"[{game['name']}] ")
    return f"{site['repo_url']}/issues/new?template=bao-loi.yml&title={title}"


def game_page(site: dict, game: dict, assets: dict) -> str:
    slug = game["slug"]
    name = game["name"]
    inst = game["installation"]
    kind = INSTALL_TYPES[inst["type"]]
    faq_html, faq_schema = render_faq(game)
    platforms = [k for k in OS_ORDER if k in game["install"]]
    app_schema = {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": f"{name} Việt Hóa",
        "operatingSystem": ", ".join(OS_NAME[k] for k in platforms),
        "applicationCategory": "GameApplication",
        "softwareVersion": game["version"],
        "inLanguage": "vi",
        "url": f"{site['base_url'].rstrip('/')}/{slug}/",
        "description": game["summary"],
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "VND"},
    }
    schema = json.dumps([app_schema] + ([faq_schema] if faq_schema else []),
                        ensure_ascii=False, indent=None)
    screens = render_screens(game)
    intro = "".join(f"<p>{escape(p)}</p>" for p in game.get("intro") or [])
    highlights = "".join(f"<li>{escape(h)}</li>" for h in game.get("highlights") or [])
    uninstall = "".join(f"<li>{u}</li>" for u in game.get("uninstall") or [])
    donate = donate_dialog(site, name)
    donate_btn = ('<button type="button" class="cafe" data-open="moi-cafe">'
                  '☕ Mời mình một ly cà phê</button>') if donate else ""
    steam_url = game.get("steam_url")
    steam_link = f'\n    <a class="btn" href="{escape(steam_url)}" rel="noopener">Trang Steam</a>' if steam_url else ""
    wiki_url = game.get("wiki_url") or (game.get("wiki") or {}).get("url")
    wiki_link = f'\n    <a class="btn" href="{escape(wiki_url)}" rel="noopener noreferrer">Wiki tiếng Việt</a>' if wiki_url else ""

    download_intro = inst.get("download_intro") or kind["download_intro"]
    if "ownership" in inst:
        ownership = " " + inst["ownership"]
    elif steam_url:
        ownership = f" Bạn cần sở hữu {name} trên Steam để cài được."
    else:
        ownership = ""
    install_intro = inst.get("install_intro") or kind["install_intro"]
    update_warning = inst.get("update_warning") or kind["update_warning"]

    body = f"""<header class="hero game-hero"><div class="wide game-heading"><div>
  <p class="kicker">{escape(site['tagline'])} · {escape(game['platform'])}</p>
  <h1>{escape(name)} Việt Hóa</h1>
  <p class="sub">Bản dịch tiếng Việt cho {escape(name)} trên {escape(inst['host'])}.</p>
  <p class="meta">Phiên bản <strong>{escape(game['version'])}</strong> · cập nhật {escape(game['updated'])}
     · khớp game build <strong>{escape(game.get('game_build') or 'chưa xác minh')}</strong></p>
  <div class="btns">
    <a class="btn primary" href="{escape(game['release_url'])}" rel="noopener">Tải và cài đặt</a>
    <a class="btn" href="#cai-dat">Hướng dẫn cài</a>{steam_link}{wiki_link}
  </div>
</div><div class="art hero-art">{cover(game, '../')}</div></div></header>

<nav class="toc"><div class="wrap">
  <a href="#gioi-thieu">Giới thiệu</a>
  <a href="#anh">Hình ảnh</a>
  <a href="#tai-ve">Tải về</a>
  <a href="#cai-dat">Cài đặt</a>
  <a href="#go-cai">Gỡ cài</a>
  <a href="#hoi-dap">Hỏi đáp</a>
  <a href="#thay-doi">Thay đổi</a>
</div></nav>

<main class="wrap guide">
<section id="gioi-thieu">
  <h2>Giới thiệu</h2>
  {intro}
  <div class="note"><p>{escape(game['naming_policy'])}</p></div>
  <ul>{highlights}</ul>
</section>

<section id="anh">
  <h2>Hình ảnh trong game</h2>
  {screens}
</section>

<section id="tai-ve">
  <h2>Tải về</h2>
  <p>{download_intro}{escape(ownership)}</p>
  {render_downloads(game, assets)}
  {digest_note()}
</section>

<section id="cai-dat">
  <h2>Hướng dẫn cài</h2>
  <p>{install_intro}</p>
  {render_tabs(game)}
  <div class="note warn"><p>{update_warning}</p></div>
</section>

<section id="go-cai">
  <h2>Gỡ cài đặt</h2>
  <ol>{uninstall}</ol>
</section>

<section id="hoi-dap">
  <h2>Hỏi đáp</h2>
  {faq_html}
</section>

<section id="thay-doi">
  <h2>Lịch sử thay đổi</h2>
  {render_changelog(game)}
</section>

<hr class="sep">
<p class="lang">Bản Việt hóa do người hâm mộ thực hiện, không liên kết với nhà phát hành hay Steam.
Vui lòng mua game để ủng hộ nhà phát triển. Gặp lỗi dịch hoặc lỗi cài?
<a href="{escape(issue_url(site, game))}" rel="noopener">Báo lỗi trên GitHub</a>.</p>
</main>

<footer><div class="wrap">
  <p><strong>{escape(name)} Việt Hóa</strong> · {escape(game['version'])} · Việt hóa bởi {escape(site['author'])}</p>
  <p><a href="../">Tất cả bản Việt hóa</a>{f' · <a href="{escape(steam_url)}" rel="noopener">Steam</a>' if steam_url else ""} · <a href="{escape(issue_url(site, game))}" rel="noopener">Báo lỗi</a></p>
  <p style="margin-top:14px">{donate_btn}</p>
</div></footer>
{donate}
"""
    title = f"{name} Việt Hóa — {kind['label']} tiếng Việt cho {inst['host']}"
    return shell(site, title=title, description=game["summary"], path=f"{slug}/", body=body,
                 extra_head=f'<script type="application/ld+json">{schema}</script>', depth=1)


def hub_page(site: dict, games: list[dict]) -> str:
    cards = []
    for g in sorted(games, key=lambda x: x["updated"], reverse=True):
        cards.append(
            f'<a class="game-link" href="{escape(g["slug"])}/">'
            f'<div class="art">{cover(g)}<span class="platform">{escape(g["platform"])}</span></div>'
            f'<div class="game-copy"><small class="status">{escape(g["status"])}</small>'
            f'<h3>{escape(g["name"])}</h3><p>{escape(g.get("blurb") or g["summary"])}</p>'
            f'<div class="card-end"><small>{escape(g["version"])}</small>'
            f'<strong>Xem bản dịch <span aria-hidden="true">→</span></strong></div></div></a>'
        )
    body = f"""<main class="wide library">
<header class="library-head">
  <p class="kicker">{escape(site['tagline'])}</p>
  <h1>Thư viện <em>Việt hóa.</em></h1>
  <p class="sub">Bản dịch tiếng Việt miễn phí cho game PC.<br>Mỗi bản có cách cài riêng — xem hướng dẫn của từng game.</p>
</header>
<section class="shelf">
  <h2>Bộ sưu tập <span>{len(cards):02}</span></h2>
  <div class="games">{''.join(cards)}</div>
</section>
</main>
<footer><div class="wide foot-inner"><div><strong>Việt hóa bởi {escape(site['author'])}</strong>
<p>Vui lòng mua game để ủng hộ nhà phát triển.</p></div><a href="#top">Về đầu trang ↑</a></div></footer>
"""
    return shell(site, title="Việt Hóa Game PC — Patch tiếng Việt",
                 description="Danh sách bản Việt hóa game PC của " + site["author"]
                 + ": patch tiếng Việt cài tự động cho Windows và Steam Deck.",
                 path="", body=body)


def release_manifest(site: dict, games: list[dict], assets: dict) -> dict:
    """Machine-readable release state, derived — never a second place to edit."""
    base = site["base_url"].rstrip("/")
    entries = []
    for g in sorted(games, key=lambda x: x["slug"]):
        base_dl = release_asset_base(g["release_url"])
        entries.append({
            "gameId": g["slug"],
            "name": g["name"],
            "platform": g["platform"],
            "installationType": g["installation"]["type"],
            "releaseVersion": g["version"],
            "compatibleGameBuilds": [g["game_build"]] if g.get("game_build") else [],
            "publishedAt": g["updated"],
            "status": "stable",
            "pageUrl": f"{base}/{g['slug']}/",
            "wikiUrl": g.get("wiki_url") or (g.get("wiki") or {}).get("url"),
            "releaseUrl": g["release_url"],
            "artifacts": [
                {
                    "os": a["os"],
                    "file": a["file"],
                    "url": f"{base_dl}/{a['file']}",
                    "size": (assets.get(f"{g['slug']}/{a['file']}") or {}).get("size"),
                    "sha256": (assets.get(f"{g['slug']}/{a['file']}") or {}).get("sha256"),
                }
                for a in g["assets"]
            ],
        })
    latest = max((g.get("page_updated") or g["updated"]) for g in games) if games else None
    return {
        "schemaVersion": MANIFEST_SCHEMA,
        "site": {"name": site["site_name"], "url": base + "/", "repo": site["repo_url"]},
        "generatedFrom": {"latestPageUpdate": latest},
        "games": entries,
    }


# ------------------------------------------------------------------------ main

def load_all() -> tuple[dict, list[dict], list[str], dict]:
    site = load(CONTENT / "site.json")
    paths = sorted((CONTENT / "games").glob("*.json"))
    games = [load(p) for p in paths]
    names = [p.name for p in paths]
    assets = (load(RELEASE_ASSETS) if RELEASE_ASSETS.exists() else {}).get("assets", {})
    return site, games, names, assets


def main(argv: list[str] | None = None) -> int:
    check_only = "--check" in (sys.argv[1:] if argv is None else argv)
    site, games, names, assets = load_all()

    errors = validate_all(site, games, assets, names)
    if errors:
        for line in errors:
            print(f"error: {line}", file=sys.stderr)
        print(f"{len(errors)} problem(s) — nothing written", file=sys.stderr)
        return 1
    if check_only:
        print(f"ok: {len(games)} game(s) valid, {sum(len(g['assets']) for g in games)} artifact(s)")
        return 0

    write_output(ROOT / "index.html", hub_page(site, games))
    for game in games:
        d = ROOT / game["slug"]
        d.mkdir(exist_ok=True)
        write_output(d / "index.html", game_page(site, game, assets))

    base = site["base_url"].rstrip("/")
    urls = [f"{base}/"] + [f"{base}/{g['slug']}/" for g in games]
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for g, u in zip([None] + games, urls):
        last = (g.get("page_updated") or g["updated"]) if g \
            else max(x.get("page_updated") or x["updated"] for x in games)
        sitemap.append(f"  <url><loc>{escape(u)}</loc><lastmod>{last}</lastmod></url>")
    sitemap.append("</urlset>")
    write_output(ROOT / "sitemap.xml", "\n".join(sitemap) + "\n")
    write_output(ROOT / "robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {base}/sitemap.xml\n")
    write_output(MANIFEST, json.dumps(release_manifest(site, games, assets),
                                     ensure_ascii=False, indent=1) + "\n")

    if site.get("custom_domain"):
        write_output(ROOT / "CNAME", site["custom_domain"] + "\n")
    write_output(ROOT / ".nojekyll", "")

    print(f"built: index.html + {len(games)} game page(s), sitemap, robots, releases.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
