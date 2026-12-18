"""Refresh the static download links from the newest public Superba release."""
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import re
from urllib.request import Request, urlopen

REPO = "krill-lab/superba"
BASE = f"https://github.com/{REPO}/releases"
INDEX = Path(__file__).resolve().parents[1] / "index.html"
PACKAGES = {
    "windows": "windows-x86_64.msi",
    "macos": "macos-universal.dmg",
    "linux": "linux-x86_64.tar.gz",
    "arm": "linux-aarch64.tar.gz",
}


def fetch_releases():
    headers = {"Accept": "application/vnd.github+json"}
    if token := os.environ.get("GH_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    request = Request(f"https://api.github.com/repos/{REPO}/releases?per_page=30", headers=headers)
    with urlopen(request, timeout=30) as response:
        return json.load(response)


def replace_once(html, pattern, replacement):
    result, count = re.subn(pattern, lambda match: replacement, html)
    if count != 1:
        raise ValueError(f"Expected one match for {pattern}, found {count}")
    return result


def render(html, releases):
    published = [r for r in releases if not r["draft"] and r.get("published_at")]
    if not published:
        raise ValueError("No published Superba releases")
    release = max(published, key=lambda r: (r["published_at"], r["id"]))
    tag = release["tag_name"]
    if not re.fullmatch(r"v?\d+\.\d+\.\d+(?:-[a-zA-Z0-9.-]+)?", tag):
        raise ValueError("Unexpected version format")
    published_at = release["published_at"]
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", published_at):
        raise ValueError("Unexpected release timestamp")
    previous = re.search(r'<a class="version"[^>]* data-published="([^"]+)"', html)
    if previous and previous[1] > published_at:
        raise ValueError("Refusing to replace the existing release with an older one")

    assets = {a["name"]: a["browser_download_url"] for a in release["assets"]
              if a["state"] == "uploaded" and a["size"] > 0}
    for platform, suffix in PACKAGES.items():
        filename = f"superba-{tag.removeprefix('v')}-{suffix}"
        url = assets.get(filename)
        if url != f"{BASE}/download/{tag}/{filename}":
            raise ValueError(f"Missing or unexpected asset: {filename}")
        html = replace_once(html, rf'<a id="{platform}" href="[^"]+"',
                            f'<a id="{platform}" href="{url}"')

    label = "预览版" if release["prerelease"] else "正式版"
    page = f"{BASE}/tag/{tag}"
    html = replace_once(html, r'<a class="version" [^>]+><i></i>[^<]+<span>[^<]+</span>',
                        f'<a class="version" href="{page}" data-published="{published_at}">'
                        f'<i></i>{tag} <span>{label}</span>')
    return replace_once(html, r'<a id="primary" href="[^"]+"', f'<a id="primary" href="{page}"')


def sync(html, releases, now=None):
    updated = render(html, releases)
    beijing = timezone(timedelta(hours=8))
    checked = (now or datetime.now(timezone.utc)).astimezone(beijing)
    return replace_once(updated, r'<time id="synced"[^>]*>[^<]*</time>',
                        f'<time id="synced" datetime="{checked.isoformat(timespec="seconds")}">'
                        f'同步于 {checked.month}月{checked.day}日 {checked:%H:%M}（北京时间）</time>')


if __name__ == "__main__":
    original = INDEX.read_text(encoding="utf-8")
    updated = sync(original, fetch_releases())
    INDEX.write_text(updated, encoding="utf-8")
    print("Verified Superba packages and refreshed the sync time.")
