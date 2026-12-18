from datetime import datetime, timezone
import unittest
from sync_release import BASE, INDEX, PACKAGES, render, sync


def fixture(version, date, preview=False):
    assets = []
    for suffix in PACKAGES.values():
        name = f"superba-{version}-{suffix}"
        assets.append(dict(name=name, state="uploaded", size=100,
                           browser_download_url=f"{BASE}/download/v{version}/{name}"))
    return dict(id=1, draft=False, prerelease=preview, tag_name="v" + version,
                published_at=date + "T12:00:00Z", assets=assets)


class SyncTests(unittest.TestCase):
    def setUp(self):
        self.html = INDEX.read_text(encoding="utf-8")
        self.stable = fixture("1.0.0", "2099-01-01")
        self.preview = fixture("1.1.0-alpha.1", "2099-01-02", True)

    def test_newest_public_release_and_repeat_run(self):
        releases = [dict(self.preview, draft=True, tag_name="draft"), self.stable, self.preview]
        updated = render(self.html, releases)
        self.assertIn("v1.1.0-alpha.1 <span>预览版", updated)
        for asset in self.preview["assets"]:
            self.assertIn(asset["browser_download_url"], updated)
        self.assertEqual(updated.count(BASE + "/tag/v1.1.0-alpha.1"), 2)
        self.assertEqual(render(updated, releases), updated)

    def test_same_release_refreshes_beijing_time_across_midnight(self):
        first = sync(self.html, [self.preview], datetime(2026, 12, 31, 15, 47, tzinfo=timezone.utc))
        second = sync(first, [self.preview], datetime(2026, 12, 31, 16, 17, tzinfo=timezone.utc))
        self.assertIn("同步于 12月31日 23:47", first)
        self.assertIn('datetime="2027-01-01T00:17:00+08:00"', second)
        self.assertIn("同步于 1月1日 00:17（北京时间）", second)
        self.assertEqual(second.count("同步于"), 1)
        self.assertIn('data-published="2099-01-02T12:00:00Z"', second)

    def test_stable_label_and_no_downgrade(self):
        self.assertIn("v1.0.0 <span>正式版", render(self.html, [self.stable]))
        with self.assertRaises(ValueError):
            render(render(self.html, [self.preview]), [self.stable])

    def test_incomplete_or_unexpected_package(self):
        for change in [dict(size=0), dict(state="new"), dict(browser_download_url="https://example.org/")]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                assets = self.preview["assets"].copy()
                assets[0] = dict(assets[0], **change)
                render(self.html, [dict(self.preview, assets=assets), self.stable])

    def test_missing_download_target(self):
        with self.assertRaises(ValueError):
            render(self.html.replace('id="arm"', 'id="unknown"'), [self.preview])
