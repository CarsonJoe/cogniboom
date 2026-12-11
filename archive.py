#!/usr/bin/env python3
"""Scrape every source cited in ledger/*/*/entry.json into that story's sources/ folder, and record in entry.json
whether each link loads (`status`, `checked`, `archived`). sources/ is gitignored: full texts stay on this machine.

X posts are read through api.fxtwitter.com, PDFs through pdftotext, HTML is reduced to plain text.
Agents don't need network for this: the server runs it after every agent run.

Usage: python3 archive.py          Self-check: python3 archive.py --test
"""
import datetime, html.parser, json, pathlib, re, shutil, subprocess, sys, tempfile, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140 Safari/537.36"
MAX_BYTES = 20_000_000
RETRY_DAYS = 7  # links that failed are retried after this long
X_POST = re.compile(r"https?://(?:www\.)?(?:x|twitter)\.com/([^/]+)/status/(\d+)")


class Text(html.parser.HTMLParser):
    SKIP = {"script", "style", "noscript", "svg", "nav", "footer", "form"}
    BLOCK = {"p", "div", "br", "li", "tr", "h1", "h2", "h3", "h4", "h5", "h6", "section", "article", "blockquote"}

    def __init__(self):
        super().__init__()
        self.out, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        self.skip += tag in self.SKIP
        if tag in self.BLOCK:
            self.out.append("\n")

    def handle_endtag(self, tag):
        self.skip -= tag in self.SKIP and self.skip > 0

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)


def html_to_text(raw):
    p = Text()
    p.feed(raw)
    lines = (" ".join(l.split()) for l in "".join(p.out).splitlines())
    return "\n".join(l for l in lines if l)


def api_url(url):
    m = X_POST.match(url)
    return f"https://api.fxtwitter.com/{m[1]}/status/{m[2]}" if m else url


def fetch(url):
    """(status, text or None). status is an HTTP code or an error name."""
    try:
        req = urllib.request.Request(api_url(url), headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=30) as r:
            body, ctype, status = r.read(MAX_BYTES), r.headers.get("Content-Type", ""), r.status
    except urllib.error.HTTPError as e:
        return e.code, None
    except Exception as e:
        return type(e).__name__, None
    if X_POST.match(url):
        return status, json.dumps(json.loads(body), indent=1, ensure_ascii=False)
    if "pdf" in ctype or body[:5] == b"%PDF-":
        if not shutil.which("pdftotext"):
            return status, None
        with tempfile.NamedTemporaryFile(suffix=".pdf") as f:
            f.write(body), f.flush()
            r = subprocess.run(["pdftotext", f.name, "-"], capture_output=True, text=True)
            return status, r.stdout or None
    return status, html_to_text(body.decode(r.headers.get_content_charset() or "utf-8", "replace"))


def archive(root=ROOT, fetch=fetch):
    today, changed = datetime.date.today(), 0
    for f in sorted((root / "ledger").glob("*/*/entry.json")):
        try:
            e = json.loads(f.read_text())
        except ValueError:
            continue  # build.py reports it
        dirty = False
        for i, s in enumerate(e.get("sources", [])):
            if s.get("archived") and (f.parent / s["archived"]).exists():
                continue
            last = s.get("checked")
            if last and s.get("status") != 200 and (today - datetime.date.fromisoformat(last)).days < RETRY_DAYS:
                continue
            status, text = fetch(s.get("url", ""))
            s["status"], s["checked"] = status, str(today)
            if status == 200 and text:
                name = f"sources/{i + 1:02d}-{re.sub(r'[^a-z0-9]+', '-', s.get('label', 'source').lower()).strip('-')[:40]}.txt"
                (f.parent / "sources").mkdir(exist_ok=True)
                (f.parent / name).write_text(f"url: {s['url']}\nfetched: {today}\n\n{text}\n")
                s["archived"] = name
            dirty = True
        if dirty:
            f.write_text(json.dumps(e, indent=2, ensure_ascii=False) + "\n")
            changed += 1
    return changed


def test():
    assert api_url("https://x.com/AnthropicAI/status/2131186019987063040?s=12") == \
        "https://api.fxtwitter.com/AnthropicAI/status/2131186019987063040"
    assert api_url("https://example.com/a") == "https://example.com/a"
    t = html_to_text("<html><script>evil()</script><h1>Title</h1><p>One  <b>two</b></p><nav>menu</nav><p>three</p>")
    assert t == "Title\nOne two\nthree", repr(t)
    root = pathlib.Path(tempfile.mkdtemp())
    d = root / "ledger" / "math" / "a"
    d.mkdir(parents=True)
    (d / "entry.json").write_text(json.dumps({"id": "a", "sources": [
        {"label": "Lean blog", "url": "https://ok"}, {"label": "dead", "url": "https://dead"}]}))
    fake = lambda url: (200, "text") if url == "https://ok" else (404, None)
    assert archive(root, fake) == 1
    s = json.loads((d / "entry.json").read_text())["sources"]
    assert s[0]["archived"] == "sources/01-lean-blog.txt" and (d / s[0]["archived"]).exists() and "archived" not in s[1]
    assert s[1]["status"] == 404
    assert archive(root, fake) == 0  # archived ones are skipped, dead ones wait RETRY_DAYS
    print("ok")


if __name__ == "__main__":
    if "--test" in sys.argv:
        sys.exit(test())
    print(f"archive: {archive()} entries updated")
