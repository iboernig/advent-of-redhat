#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Advent of Red Hat — an advent calendar of Red Hat tech tips.

A dependency-free static site generator: each day in December (1-24)
unlocks a door revealing a bite-sized tip written in Markdown.

Usage:
    python3 generate.py              build site/ from content/
    python3 generate.py --serve      build, then serve on localhost:8765
    python3 generate.py --init 7     scaffold content/day-07.md
    python3 generate.py --clean      remove the generated site/

Doors unlock client-side on their December date. Append ?preview to
the URL to open every door regardless of date.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import sys
import threading
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONTENT_DIR = ROOT / "content"
SITE_DIR = ROOT / "site"

NUM_DAYS = 24
YEAR = 2026  # the December this calendar covers
PORT = 8765


# --------------------------------------------------------------- content


class Door:
    """One calendar door, backed by content/day-NN.md (or empty)."""

    def __init__(self, number: int) -> None:
        self.number = number
        self.title: str | None = None
        self.tags: list[str] = []
        self.body_html: str | None = None

    @property
    def has_content(self) -> bool:
        return self.body_html is not None


def parse_frontmatter(raw: str) -> tuple[dict[str, str], str]:
    """Split '--- key: value ---' frontmatter from a Markdown body."""
    meta: dict[str, str] = {}
    body = raw
    if raw.startswith("---"):
        parts = raw.split("---", 2)
        if len(parts) == 3:
            for line in parts[1].strip().splitlines():
                if ":" in line:
                    key, value = line.split(":", 1)
                    meta[key.strip().lower()] = value.strip()
            body = parts[2]
    return meta, body


def load_doors() -> list[Door]:
    doors = [Door(n) for n in range(1, NUM_DAYS + 1)]
    for door in doors:
        path = CONTENT_DIR / f"day-{door.number:02d}.md"
        if not path.exists():
            continue
        meta, body = parse_frontmatter(path.read_text(encoding="utf-8"))
        door.title = meta.get("title") or f"Door {door.number}"
        door.tags = [t.strip() for t in meta.get("tags", "").split(",") if t.strip()]
        door.body_html = markdown(body.strip())
    return doors


# -------------------------------------------------------------- markdown


def safe_url(url: str) -> str:
    """Only allow absolute http(s)/mailto or site-relative URLs."""
    if url.startswith(("http://", "https://", "mailto:", "#", "/")):
        return url
    return "#"


def inline(text: str) -> str:
    """Render inline Markdown (HTML-escaping first)."""
    text = html.escape(text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)
    text = re.sub(
        r"\[([^\]]+)\]\(([^)\s]+)\)",
        lambda m: f'<a href="{safe_url(m.group(2))}">{m.group(1)}</a>',
        text,
    )
    return text


def markdown(text: str) -> str:
    """Tiny Markdown subset: headings, lists, code fences, paragraphs."""
    out: list[str] = []
    para: list[str] = []
    code: list[str] = []
    in_code = False
    in_list = False

    def flush_para() -> None:
        nonlocal para
        if para:
            out.append("<p>" + " ".join(para) + "</p>")
            para = []

    def flush_list() -> None:
        nonlocal in_list
        if in_list:
            out.append("</ul>")
            in_list = False

    for line in text.splitlines():
        stripped = line.strip()

        if stripped.startswith("```"):
            if in_code:
                out.append("<pre><code>" + html.escape("\n".join(code)) + "</code></pre>")
                code = []
                in_code = False
            else:
                flush_para()
                flush_list()
                in_code = True
            continue

        if in_code:
            code.append(line)
            continue

        if not stripped:
            flush_para()
            flush_list()
            continue

        heading = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if heading:
            flush_para()
            flush_list()
            level = min(len(heading.group(1)) + 1, 6)
            out.append(f"<h{level}>{inline(heading.group(2))}</h{level}>")
            continue

        item = re.match(r"^[-*]\s+(.*)$", stripped)
        if item:
            flush_para()
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append("<li>" + inline(item.group(1)) + "</li>")
            continue

        para.append(inline(stripped))

    if in_code:  # unterminated fence
        out.append("<pre><code>" + html.escape("\n".join(code)) + "</code></pre>")
    flush_para()
    flush_list()
    return "\n".join(out)


# ------------------------------------------------------------- templates

HAT_SVG = (
    '<svg class="hat" viewBox="0 0 100 62" xmlns="http://www.w3.org/2000/svg" '
    'aria-hidden="true"><path d="M18 44 C22 16 78 16 82 44 L82 46 C90 47 '
    '96 51 92 55 C74 61 26 61 8 55 C4 51 10 47 18 46 Z" fill="#ee0000"/></svg>'
)

FOOTER = (
    "Unofficial and made with good cheer &mdash; not affiliated with "
    "Red Hat, Inc."
)

CSS = """
:root {
  --red: #ee0000;
  --red-dark: #a30000;
  --bg: #0c0d12;
  --panel: #161821;
  --line: #3a3f52;
  --text: #e8e9ee;
  --muted: #9aa0b0;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  min-height: 100vh;
  font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
  background: radial-gradient(1200px 500px at 50% -10%, rgba(238, 0, 0, 0.18), transparent 60%), var(--bg);
  color: var(--text);
}
a { color: #ff7a70; }
header { text-align: center; padding: 2.5rem 1rem 0; }
header .hat { width: 86px; filter: drop-shadow(0 6px 16px rgba(238, 0, 0, 0.45)); }
header h1 { font-size: clamp(2rem, 6vw, 3.4rem); letter-spacing: -0.02em; margin: 0.4rem 0 0; }
header .sub { color: var(--muted); margin: 0.5rem 0 0; }
.grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
  gap: 16px;
  max-width: 1100px;
  margin: 2.5rem auto;
  padding: 0 1.5rem;
}
.door {
  position: relative;
  aspect-ratio: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 0.5rem;
  border-radius: 12px;
  background: linear-gradient(160deg, var(--red), var(--red-dark));
  color: #fff;
  text-decoration: none;
  box-shadow: 0 4px 14px rgba(238, 0, 0, 0.25);
  transition: transform 0.15s ease, box-shadow 0.15s ease;
}
.door:hover { transform: translateY(-4px); box-shadow: 0 8px 22px rgba(238, 0, 0, 0.4); }
.door .num { font-size: 2.4rem; font-weight: 800; }
.door .label {
  margin-top: 0.35rem;
  font-size: 0.72rem;
  line-height: 1.25;
  text-align: center;
  opacity: 0.85;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
.door .lock { display: none; position: absolute; top: 10px; right: 12px; opacity: 0.8; }
.door.locked {
  background: linear-gradient(160deg, #2a2d3a, #1b1d27);
  color: var(--muted);
  box-shadow: none;
  cursor: not-allowed;
}
.door.locked .num { color: var(--muted); }
.door.locked .label { visibility: hidden; }
.door.locked .lock { display: block; }
.door.empty { background: linear-gradient(160deg, #232633, #161821); border: 1px dashed var(--line); box-shadow: none; }
.door.empty .num { color: var(--line); }
@keyframes shake { 0%, 100% { transform: translateX(0); } 25% { transform: translateX(-6px); } 75% { transform: translateX(6px); } }
.door.shake { animation: shake 0.3s ease; }
.snow {
  position: fixed;
  top: -2vh;
  pointer-events: none;
  color: #fff;
  opacity: 0.5;
  animation-name: fall;
  animation-timing-function: linear;
  animation-iteration-count: infinite;
}
@keyframes fall { to { transform: translateY(105vh); } }
#toast {
  position: fixed;
  bottom: 1.5rem;
  left: 50%;
  transform: translateX(-50%) translateY(20px);
  background: var(--panel);
  border: 1px solid var(--line);
  border-radius: 10px;
  padding: 0.7rem 1.2rem;
  opacity: 0;
  transition: opacity 0.25s ease, transform 0.25s ease;
  pointer-events: none;
}
#toast.show { opacity: 1; transform: translateX(-50%) translateY(0); }
footer { text-align: center; color: var(--muted); font-size: 0.8rem; padding: 1rem 1.5rem 3rem; }
main.article { max-width: 760px; margin: 0 auto; padding: 2.5rem 1.5rem 4rem; }
.article .kicker { color: var(--red); font-weight: 700; text-transform: uppercase; letter-spacing: 0.12em; font-size: 0.8rem; margin: 0; }
.article h1 { font-size: 2rem; margin: 0.3rem 0 1rem; }
.article .tags { display: flex; gap: 0.5rem; margin: 0 0 1.5rem; flex-wrap: wrap; }
.tag { font-size: 0.72rem; background: var(--panel); border: 1px solid var(--line); color: var(--muted); padding: 0.15rem 0.6rem; border-radius: 999px; }
.article pre {
  background: #101219;
  border: 1px solid #262a3a;
  border-left: 3px solid var(--red);
  border-radius: 8px;
  padding: 1rem;
  overflow-x: auto;
  font-size: 0.9rem;
}
code { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }
p code, li code { background: var(--panel); padding: 0.1rem 0.35rem; border-radius: 5px; font-size: 0.9em; }
.article .nav { display: flex; justify-content: space-between; gap: 1rem; margin-top: 3rem; }
.article .nav a { color: var(--muted); text-decoration: none; border: 1px solid var(--line); padding: 0.5rem 1rem; border-radius: 8px; }
.article .nav a:hover { color: var(--text); border-color: var(--red); }
@media (prefers-reduced-motion: reduce) {
  .snow { display: none; }
  .door, #toast { transition: none; }
}
"""

# Preview mode (?preview) must survive navigation from the calendar to
# day pages and back, but links carry no query string. So the flag is
# remembered in sessionStorage for the tab: set on first sight of the
# query param, honored on every page until the tab closes.
PREVIEW_JS = """function previewEnabled() {
  var params = new URLSearchParams(location.search);
  if (params.has("preview")) {
    try { sessionStorage.setItem("aor-preview", "1"); } catch (err) {}
    return true;
  }
  try { return sessionStorage.getItem("aor-preview") === "1"; } catch (err) {}
  return false;
}
"""

JS = PREVIEW_JS + """
const DOORS = __DOORS__;
const PREVIEW = previewEnabled();
const toast = document.getElementById("toast");
let toastTimer = null;

function unlocked(n) {
  if (PREVIEW) return true;
  return new Date() >= new Date(__YEAR__, 11, n);
}

function say(message) {
  toast.textContent = message;
  toast.classList.add("show");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => toast.classList.remove("show"), 2600);
}

document.querySelectorAll(".door").forEach((door) => {
  const n = parseInt(door.dataset.day, 10);
  const info = DOORS[n - 1];
  if (!unlocked(n)) door.classList.add("locked");
  else if (!info.has) door.classList.add("empty");
  door.addEventListener("click", (event) => {
    if (!unlocked(n)) {
      event.preventDefault();
      door.classList.remove("shake");
      void door.offsetWidth;
      door.classList.add("shake");
      say("Locked until December " + n + "!");
      return;
    }
    if (!info.has) {
      event.preventDefault();
      say("Door " + n + " is not written yet.");
    }
  });
});
"""

INDEX_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark">
<title>Advent of Red Hat</title>
<style>
__CSS__
</style>
</head>
<body>
__SNOW__
<header>
  __HAT__
  <h1>Advent of Red Hat</h1>
  <p class="sub">__SUBTITLE__</p>
</header>
<main class="grid">
__DOORS__
</main>
<footer>__FOOTER__</footer>
<div id="toast" role="status"></div>
<script>
__JS__
</script>
</body>
</html>
"""

DAY_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark">
<title>__TITLE__ — Advent of Red Hat</title>
<style>
__CSS__
</style>
</head>
<body>
__SNOW__
<main class="article">
  <p class="kicker">December __DAY__ · Advent of Red Hat</p>
  <h1>__TITLE__</h1>
  <div class="tags">__TAGS__</div>
  __BODY__
  <div class="nav">
    __PREV__
    <a href="index.html">All doors</a>
    __NEXT__
  </div>
</main>
<script>
__PREVIEW_JS__
if (!previewEnabled() &&
    new Date() < new Date(__YEAR__, 11, __DAY__)) {
  document.body.innerHTML =
    '<main class="article" style="text-align:center;margin-top:20vh">' +
    '<h1>&#128274;</h1>' +
    '<p>This door unlocks on December __DAY__, __YEAR__.</p>' +
    '<p><a href="index.html">Back to the calendar</a></p></main>';
}
</script>
</body>
</html>
"""


# ---------------------------------------------------------------- render


def snowflakes(count: int = 36) -> str:
    """Deterministic CSS snowfall, so builds are reproducible."""
    spans = []
    for i in range(count):
        left = (i * 37) % 100
        duration = 7 + (i % 6) * 2.5
        delay = -((i * 1.3) % 12)
        size = 8 + (i % 4) * 3
        spans.append(
            f'<span class="snow" style="left:{left}%;'
            f'animation-duration:{duration}s;animation-delay:{delay}s;'
            f'font-size:{size}px">&#10022;</span>'
        )
    return "\n".join(spans)


def render_door(door: Door) -> str:
    label = html.escape(door.title) if door.has_content else "not written yet"
    return (
        f'<a class="door" data-day="{door.number}" href="day-{door.number:02d}.html">'
        f'<span class="num">{door.number}</span>'
        f'<span class="label">{label}</span>'
        f'<span class="lock">&#128274;</span>'
        f"</a>"
    )


def nav_link(door: Door, direction: int) -> str:
    n = door.number + direction
    if 1 <= n <= NUM_DAYS:
        arrow = "&larr;" if direction < 0 else "&rarr;"
        return f'<a href="day-{n:02d}.html">Day {n} {arrow}</a>'
    return "<span></span>"


def build() -> None:
    if not CONTENT_DIR.exists():
        sys.exit("content/ directory not found — run from the project root.")
    doors = load_doors()
    SITE_DIR.mkdir(exist_ok=True)

    doors_json = json.dumps([{"n": d.number, "has": d.has_content} for d in doors])
    index = (
        INDEX_TEMPLATE.replace("__CSS__", CSS)
        .replace("__SNOW__", snowflakes())
        .replace("__HAT__", HAT_SVG)
        .replace(
            "__SUBTITLE__",
            f"{NUM_DAYS} days of bite-sized Red Hat tips &mdash; December {YEAR}",
        )
        .replace("__DOORS__", "\n".join(render_door(d) for d in doors))
        .replace("__FOOTER__", FOOTER)
        .replace(
            "__JS__",
            JS.replace("__DOORS__", doors_json).replace("__YEAR__", str(YEAR)),
        )
    )
    (SITE_DIR / "index.html").write_text(index, encoding="utf-8")

    for door in doors:
        if not door.has_content:
            continue
        tags = "".join(
            f'<span class="tag">{html.escape(t)}</span>' for t in door.tags
        )
        page = (
            DAY_TEMPLATE.replace("__CSS__", CSS)
            .replace("__SNOW__", snowflakes())
            .replace("__PREVIEW_JS__", PREVIEW_JS)
            .replace("__DAY__", str(door.number))
            .replace("__YEAR__", str(YEAR))
            .replace("__TITLE__", html.escape(door.title))
            .replace("__TAGS__", tags)
            .replace("__BODY__", door.body_html)
            .replace("__PREV__", nav_link(door, -1))
            .replace("__NEXT__", nav_link(door, +1))
        )
        (SITE_DIR / f"day-{door.number:02d}.html").write_text(page, encoding="utf-8")

    written = sum(1 for d in doors if d.has_content)
    print(f"Built site/ — {written}/{NUM_DAYS} doors written, {NUM_DAYS - written} to go.")


def serve() -> None:
    class Handler(SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(SITE_DIR), **kwargs)

        def log_message(self, fmt, *args):
            print(f"  {self.address_string()} — {fmt % args}")

    url = f"http://localhost:{PORT}/"
    print(f"Serving {SITE_DIR} at {url} (Ctrl-C to stop)")
    threading.Timer(0.5, webbrowser.open, [url]).start()
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()


def init_day(number: int) -> None:
    if not 1 <= number <= NUM_DAYS:
        sys.exit(f"Day must be between 1 and {NUM_DAYS}.")
    path = CONTENT_DIR / f"day-{number:02d}.md"
    if path.exists():
        sys.exit(f"{path} already exists.")
    CONTENT_DIR.mkdir(exist_ok=True)
    stub = (
        "---\n"
        f"title: Short, catchy title for day {number}\n"
        "tags: redhat, tip\n"
        "---\n\n"
        "One-paragraph summary of the tip.\n\n"
        "## Try it\n\n"
        "```\ncommands here\n```\n\n"
        "## Why it matters\n\n"
        "Why this deserves a door on the calendar.\n"
    )
    path.write_text(stub, encoding="utf-8")
    print(f"Created {path} — now fill it with something merry.")


def clean() -> None:
    if SITE_DIR.exists():
        shutil.rmtree(SITE_DIR)
        print("Removed site/.")
    else:
        print("Nothing to clean.")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Build the Advent of Red Hat calendar."
    )
    parser.add_argument(
        "--serve", action="store_true", help="build, then serve on localhost"
    )
    parser.add_argument(
        "--init", type=int, metavar="N", help="scaffold content/day-NN.md"
    )
    parser.add_argument(
        "--clean", action="store_true", help="remove the generated site/"
    )
    args = parser.parse_args()

    if args.clean:
        clean()
        return
    if args.init:
        init_day(args.init)
        return
    build()
    if args.serve:
        serve()


if __name__ == "__main__":
    main()
