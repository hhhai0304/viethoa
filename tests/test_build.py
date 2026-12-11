#!/usr/bin/env python3
"""Regression tests for the site generator and its content contracts.

    python3 -m unittest discover -s tests -v

These are stdlib unittest — no pytest — so they run anywhere Python 3.9+ does.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import build

SITE = json.loads((ROOT / "content" / "site.json").read_text(encoding="utf-8"))
ASSETS = json.loads((ROOT / "content" / "release-assets.json").read_text(encoding="utf-8"))["assets"]


def fixture(**installation) -> dict:
    """A minimal valid game; installation defaults to a plain installer page."""
    installation.setdefault("type", "installer")
    installation.setdefault("host", "PC (Windows)")
    return {
        "slug": "demo",
        "name": "Demo Game",
        "platform": "PC",
        "status": "Hoàn thành",
        "version": "v1.0.0",
        "updated": "2026-01-02",
        "summary": "Một bản dịch thử.",
        "intro": ["Giới thiệu."],
        "highlights": ["Điểm nổi bật."],
        "naming_policy": "Tên riêng giữ tiếng Anh.",
        "installation": installation,
        "install": {"windows": ["Tải và chạy."]},
        "uninstall": ["Xác minh tệp."],
        "assets": [{"os": "windows", "file": "demo.zip", "pending": True}],
        "release_url": "https://github.com/hhhai0304/viethoa/releases/tag/demo-v1.0.0",
        "changelog": [{"version": "v1.0.0", "date": "2026-01-02", "items": ["Phát hành."]}],
    }


def errors_for(game: dict, assets: dict | None = None) -> list[str]:
    found: list[str] = []
    build.validate_game(game, f"{game.get('slug', 'x')}.json", SITE, assets or {}, found)
    return found


class InstallationTypes(unittest.TestCase):
    def test_installer_page_states_installer_and_steam_ownership(self):
        game = fixture()
        game["steam_url"] = "https://store.steampowered.com/app/1/"
        game["appid"] = 1
        html = build.game_page(SITE, game, ASSETS)
        self.assertIn("Installer tự tìm thư mục cài game", html)
        self.assertIn("Bạn cần sở hữu Demo Game trên Steam", html)
        self.assertIn(">Steam</a>", html)

    def test_mod_page_never_claims_an_installer(self):
        game = fixture(type="mod", host="bản recomp PC (Windows)")
        game["install"] = {"windows": ["Chép thư mục vào <code>mods/</code>."]}
        game["installation"]["ownership"] = "Bạn cần bản game của riêng mình."
        html = build.game_page(SITE, game, ASSETS)
        self.assertNotIn("Installer", html)
        self.assertNotIn("Steam để cài được", html)
        self.assertNotIn('href="#">Steam', html)
        self.assertIn("mods/", html)
        self.assertIn("Bạn cần bản game của riêng mình.", html)

    def test_file_replacement_page_has_no_installer_copy(self):
        game = fixture(type="file_replacement", host="PC (Windows và Steam Deck)")
        html = build.game_page(SITE, game, ASSETS)
        self.assertNotIn("Installer tự tìm", html)
        self.assertIn("giải nén đè lên thư mục cài", html)

    def test_per_game_override_wins(self):
        game = fixture()
        game["installation"]["update_warning"] = "Cảnh báo riêng của game này."
        html = build.game_page(SITE, game, ASSETS)
        self.assertIn("Cảnh báo riêng của game này.", html)
        self.assertNotIn("Mỗi lần Steam cập nhật game", html)

    def test_unknown_installation_key_is_rejected(self):
        game = fixture()
        game["installation"]["typ"] = "mod"  # typo of "type"
        self.assertTrue(any("unknown field installation.'typ'" in e for e in errors_for(game)))
        bad = fixture()
        bad["installation"]["type"] = "installr"
        self.assertTrue(any("installation.type" in e for e in errors_for(bad)))


class Validation(unittest.TestCase):
    def test_clean_fixture_has_no_errors(self):
        self.assertEqual(errors_for(fixture()), [])

    def test_missing_installation_is_rejected(self):
        game = fixture()
        del game["installation"]
        self.assertTrue(any("installation" in e for e in errors_for(game)))

    def test_unknown_top_level_field_is_rejected(self):
        game = fixture()
        game["installer"] = {}
        self.assertTrue(any("unknown field 'installer'" in e for e in errors_for(game)))

    def test_declared_asset_needs_a_measured_record(self):
        game = fixture()
        game["assets"] = [{"os": "windows", "file": "demo.zip"}]
        errors = errors_for(game)
        self.assertTrue(any("sync_release_assets" in e for e in errors), errors)
        good = errors_for(game, {"demo/demo.zip": {"size": 12, "sha256": "a" * 64}})
        self.assertEqual(good, [])

    def test_changelog_head_must_match_version(self):
        game = fixture()
        game["version"] = "v1.0.1"
        self.assertTrue(any("must equal version" in e for e in errors_for(game)))

    def test_version_and_date_formats(self):
        game = fixture()
        game["version"] = "1.0"
        game["updated"] = "2026-13-45"
        errors = errors_for(game)
        self.assertTrue(any("must look like v1.2.3" in e for e in errors))
        self.assertTrue(any("is not a real date" in e for e in errors))

    def test_slug_must_match_filename(self):
        game = fixture()
        errors: list[str] = []
        build.validate_game(game, "other.json", SITE, {}, errors)
        self.assertTrue(any("does not match filename" in e for e in errors))

    def test_install_platform_must_be_supported(self):
        game = fixture()
        game["install"] = {"switch": ["Chép vào thẻ nhớ."]}
        self.assertTrue(any("is not a supported platform" in e for e in errors_for(game)))

    def test_screenshot_alt_is_required(self):
        game = fixture()
        game["screens"] = [{"src": "../static/favicon.svg"}]
        self.assertTrue(any("alt is required" in e for e in errors_for(game)))

    def test_duplicate_os_file_pair_is_rejected(self):
        game = fixture()
        game["assets"] = [{"os": "windows", "file": "a.zip", "pending": True},
                          {"os": "windows", "file": "a.zip", "pending": True}]
        self.assertTrue(any("duplicate" in e for e in errors_for(game)))


class RenderedOutput(unittest.TestCase):
    def test_download_card_shows_published_digest(self):
        game = fixture()
        game["assets"] = [{"os": "windows", "file": "demo.zip"}]
        html = build.game_page(SITE, game, {"demo/demo.zip": {"size": 1740699, "sha256": "b" * 64}})
        self.assertIn("b" * 64, html)
        self.assertIn("1,7 MB", html)

    def test_faq_keeps_inline_code_but_schema_stays_plain(self):
        game = fixture()
        game["faq"] = [{"q": "Câu hỏi?", "a": "Bật <code>mods/</code> lên."}]
        html = build.game_page(SITE, game, ASSETS)
        self.assertIn("<p>Bật <code>mods/</code> lên.</p>", html)
        schema = json.loads(re.search(r'application/ld\+json">(.*?)</script>', html, re.DOTALL).group(1))
        faq = next(s for s in schema if s.get("@type") == "FAQPage")
        self.assertEqual(faq["mainEntity"][0]["acceptedAnswer"]["text"], "Bật mods/ lên.")

    def test_page_renders_only_its_own_game(self):
        """No page may inherit another game's name, store link or instructions."""
        games = [json.loads(p.read_text(encoding="utf-8"))
                 for p in sorted((ROOT / "content" / "games").glob("*.json"))]
        for game in games:
            html = build.game_page(SITE, game, ASSETS)
            for other in games:
                if other["name"] == game["name"]:
                    continue
                for artifact in [a["file"] for a in other["assets"]]:
                    self.assertNotIn(artifact, html, f"{game['slug']} links {other['slug']}'s artifact")
                self.assertNotIn(other["name"], html,
                                 f"{game['slug']} mentions {other['name']}")

    def test_missing_steam_url_renders_no_steam_link(self):
        game = fixture()
        html = build.game_page(SITE, game, ASSETS)
        self.assertNotIn("steampowered", html)


class PublishedSite(unittest.TestCase):
    def test_asset_url_is_independent_of_checkout_line_endings(self):
        with TemporaryDirectory() as tmp, patch.object(build, "STATIC", Path(tmp)):
            style = Path(tmp) / "style.css"
            content = b"body {\n  color: black;\n}\n"
            style.write_bytes(content)
            lf_url = build.asset_url(style.name)
            style.write_bytes(content.replace(b"\n", b"\r\n"))
            self.assertEqual(build.asset_url(style.name), lf_url)

    def test_generated_pages_are_current_and_deterministic(self):
        """Regenerating must not change a byte: generated output is committed."""
        site, games, names, assets = build.load_all()
        errors = build.validate_all(site, games, assets, names)
        self.assertEqual(errors, [], errors)
        before = {p: p.read_bytes() for p in
                  [ROOT / "index.html", ROOT / "releases.json", ROOT / "sitemap.xml"]
                  + [ROOT / g["slug"] / "index.html" for g in games]}
        self.assertEqual(build.main([]), 0)
        for path, data in before.items():
            self.assertEqual(path.read_bytes(), data,
                             f"{path.relative_to(ROOT)} is stale — run python3 build.py")

    def test_every_local_reference_exists(self):
        games = build.load_all()[1]
        pages = [ROOT / "index.html"] + [ROOT / g["slug"] / "index.html" for g in games]
        checked = 0
        for page in pages:
            html = page.read_text(encoding="utf-8")
            for ref in re.findall(r'(?:href|src)="([^"#][^"]*)"', html):
                if ref.startswith(("http://", "https://", "data:", "mailto:")):
                    continue
                ref = ref.split("?")[0]
                target = (page.parent / ref).resolve()
                self.assertTrue(target.exists(), f"{page.relative_to(ROOT)} -> {ref} is missing")
                checked += 1
        self.assertGreater(checked, 10)

    def test_release_manifest_matches_measured_assets(self):
        manifest = json.loads((ROOT / "releases.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["schemaVersion"], build.MANIFEST_SCHEMA)
        seen = set()
        for game in manifest["games"]:
            for art in game["artifacts"]:
                key = f"{game['gameId']}/{art['file']}"
                self.assertEqual(art["sha256"], ASSETS[key]["sha256"])
                self.assertEqual(art["size"], ASSETS[key]["size"])
                self.assertTrue(art["url"].startswith("https://github.com/"))
                seen.add(key)
        self.assertEqual(seen, set(ASSETS), "a measured asset is not published on any page")

    def test_check_mode_writes_nothing(self):
        result = subprocess.run([sys.executable, "build.py", "--check"], cwd=ROOT,
                                check=False, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("ok:", result.stdout)


if __name__ == "__main__":
    unittest.main()
