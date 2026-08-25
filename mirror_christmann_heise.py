"""Small, bounded offline mirror for the public christmann-heise.de website."""
from __future__ import annotations

import hashlib
import os
import re
import sys
from collections import deque
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit, urlunsplit
from urllib.request import Request, urlopen

ORIGIN = "https://christmann-heise.de"
HOST = "christmann-heise.de"
OUT = Path("christmann-heise.de")
MAX_PAGES = 40
MAX_ASSETS = 160


def clean_url(value: str) -> str:
    parts = urlsplit(value)
    return urlunsplit((parts.scheme or "https", parts.netloc or HOST, parts.path or "/", parts.query, ""))


def is_local(url: str) -> bool:
    return urlsplit(url).netloc.lower() in {HOST, "www." + HOST}


def local_name(url: str, content_type: str = "") -> Path:
    parts = urlsplit(url)
    path = unquote(parts.path)
    if not path or path.endswith("/"):
        path += "index.html"
    if path == "/":
        path = "/index.html"
    rel = Path(path.lstrip("/"))
    if parts.query:
        digest = hashlib.sha256(parts.query.encode()).hexdigest()[:12]
        rel = rel.with_name(f"{rel.stem}__q_{digest}{rel.suffix}")
    if not rel.suffix and "html" in content_type:
        rel = rel / "index.html"
    return rel


class References(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=False)
        self.urls: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for key, value in attrs:
            if value and key.lower() in {"href", "src", "poster", "data-src"}:
                self.urls.append(value)
            elif value and key.lower() == "srcset":
                self.urls.extend(item.strip().split()[0] for item in value.split(",") if item.strip())


def fetch(url: str) -> tuple[bytes, str]:
    req = Request(url, headers={"User-Agent": "Mozilla/5.0 (offline archival mirror; contact: local user)"})
    with urlopen(req, timeout=25) as response:
        return response.read(), response.headers.get_content_type()


def rewrite_html(text: str, base: str, known: dict[str, Path]) -> str:
    def repl(match: re.Match[str]) -> str:
        prefix, raw, suffix = match.groups()
        absolute = clean_url(urljoin(base, raw))
        target = known.get(absolute)
        if target is None:
            return match.group(0)
        source = OUT / known[clean_url(base)]
        relative = os.path.relpath(OUT / target, source.parent).replace("\\", "/")
        return f"{prefix}{relative}{suffix}"

    return re.sub(r'((?:href|src|poster|data-src)\s*=\s*["\'])([^"\']+)(["\'])', repl, text, flags=re.I)


def main() -> int:
    OUT.mkdir(exist_ok=True)
    pending_pages: deque[str] = deque([ORIGIN + "/"])
    pending_assets: deque[str] = deque()
    seen: set[str] = set()
    known: dict[str, Path] = {}
    html: dict[str, str] = {}

    while pending_pages and len(html) < MAX_PAGES:
        url = clean_url(pending_pages.popleft())
        if url in seen:
            continue
        seen.add(url)
        try:
            data, content_type = fetch(url)
        except Exception as exc:
            print(f"SKIP page {url}: {exc}", file=sys.stderr)
            continue
        if "html" not in content_type:
            pending_assets.append(url)
            continue
        path = local_name(url, content_type)
        known[url] = path
        text = data.decode("utf-8", errors="replace")
        html[url] = text
        refs = References()
        refs.feed(text)
        for raw in refs.urls:
            absolute = clean_url(urljoin(url, raw))
            if not is_local(absolute):
                continue
            suffix = Path(urlsplit(absolute).path).suffix.lower()
            if suffix in {"", ".html", ".htm", ".php"} or urlsplit(absolute).path.endswith("/"):
                pending_pages.append(absolute)
            else:
                pending_assets.append(absolute)
        print(f"PAGE  {url}")

    asset_count = 0
    while pending_assets and asset_count < MAX_ASSETS:
        url = clean_url(pending_assets.popleft())
        if url in seen:
            continue
        seen.add(url)
        try:
            data, content_type = fetch(url)
        except Exception as exc:
            print(f"SKIP asset {url}: {exc}", file=sys.stderr)
            continue
        path = local_name(url, content_type)
        destination = OUT / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(data)
        known[url] = path
        asset_count += 1
        print(f"ASSET {url}")

    for url, text in html.items():
        destination = OUT / known[url]
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(rewrite_html(text, url, known), encoding="utf-8")

    (OUT / "README.txt").write_text(
        "Offline mirror of https://christmann-heise.de/\n"
        f"Pages saved: {len(html)}\nAssets saved: {asset_count}\n"
        "Open index.html in a browser. External embedded resources remain online.\n",
        encoding="utf-8",
    )
    print(f"Saved {len(html)} pages and {asset_count} assets to {OUT.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
