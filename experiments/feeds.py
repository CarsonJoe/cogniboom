"""Private shadow panel. Fetch only configured feeds, never follow item URLs."""
import argparse
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
import json
from pathlib import Path
import re
import sqlite3
import subprocess
from urllib.parse import urlsplit, parse_qsl, urlencode
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
PANEL = {
    "nasa": "https://www.nasa.gov/feed/",
    "nasa-news": "https://www.nasa.gov/news-release/feed/",
    "nature": "https://www.nature.com/nature.rss",
    "ncomms": "https://www.nature.com/ncomms.rss",
    "openai": "https://openai.com/news/rss.xml",
}


LABS = {
    "anthropic-news": "https://www.anthropic.com/news",
    "anthropic-research": "https://www.anthropic.com/research",
    "deepmind": "https://deepmind.google/blog/rss.xml",
    "google-research": "https://research.google/blog/rss/",
    "microsoft-research": "https://www.microsoft.com/en-us/research/feed/",
}


def anthropic(data, section):
    """Read publisher-supplied article IDs from Next.js JSON. Never execute scripts."""
    decoder = json.JSONDecoder()
    data = data.decode()
    found = set()
    for match in re.finditer(r"self\.__next_f\.push\(", data):
        try:
            chunk, _ = decoder.raw_decode(data, match.end())
        except ValueError:
            continue
        if not isinstance(chunk, list) or len(chunk) < 2 or not isinstance(chunk[1], str):
            continue
        for article in re.finditer(r'\{"(?:_id|_type|articleType)":', chunk[1]):
            try:
                item, _ = decoder.raw_decode(chunk[1], article.start())
            except ValueError:
                continue
            if item.get("_type") != "article" or item.get("articleType") != section:
                continue
            slug = item.get("slug")
            slug = slug.get("current") if isinstance(slug, dict) else slug
            date, title = item.get("publishedOn"), item.get("title")
            if not (isinstance(slug, str) and re.fullmatch("[a-zA-Z0-9_-]+", slug)
                    and isinstance(date, str) and isinstance(title, str) and slug not in found):
                continue
            try:
                datetime.strptime(date[:10], "%Y-%m-%d")
            except ValueError:
                continue
            found.add(slug)
            yield "anthropic.com/" + section + "/" + slug, date[:10], title[:500]


def key(url):
    u = urlsplit(url.strip())
    if u.scheme not in ("http", "https") or not u.hostname or not u.path.strip("/"):
        return None
    path = u.path.rstrip("/")
    if u.hostname in ("www.nature.com", "nature.com") and path.startswith("/articles/"):
        return "doi:10.1038/" + path.split("/")[-1].lower()
    if u.hostname in ("doi.org", "dx.doi.org"):
        return "doi:" + path[1:].lower()
    query = urlencode(sorted((k,v) for k,v in parse_qsl(u.query) if not k.startswith("utm_")))
    return u.hostname.removeprefix("www.") + path + ("?" + query if query else "")


def items(data):
    if len(data) > 8_000_000 or b"<!DOCTYPE" in data.upper():
        raise ValueError("unsafe or oversized XML")
    root = ET.fromstring(data)
    for node in root.findall(".//{*}item"):
        link = node.findtext("{*}link") or ""
        identity = key(link)
        if not identity:
            continue
        date = node.findtext("{*}pubDate") or node.findtext("{*}date") or ""
        try:
            stamp = parsedate_to_datetime(date).isoformat()
        except (ValueError, TypeError):
            stamp = date[:32]
        yield identity, stamp, (node.findtext("{*}title") or "").strip()[:500]


def connect(root):
    folder = root / ".experiments"
    folder.mkdir(exist_ok=True)
    db = sqlite3.connect(folder / "feeds.sqlite")
    db.executescript("""
    CREATE TABLE IF NOT EXISTS finds(source, identity, published, title, seen, PRIMARY KEY(source,identity));
    CREATE INDEX IF NOT EXISTS published ON finds(published);
    CREATE TABLE IF NOT EXISTS polls(source, observed, count, error);
    """)
    return db


def now():
    return datetime.now(timezone.utc).isoformat()


def poll(db):
    for name, url in (PANEL | LABS).items():
        error, records = "", []
        try:
            data = subprocess.run(["curl", "-fsSL", "--compressed", "--proto", "=https", "--max-time", "20",
                                   "--max-filesize", "8000000", url], capture_output=True,
                                  check=True, timeout=25).stdout
            records = list(anthropic(data, name.split("-")[1]) if name.startswith("anthropic-")
                           else items(data))
            if not records:
                error = "empty or incompatible feed"
        except Exception as exc:
            error = str(exc)[:180]
        stamp = now()
        with db:
            db.executemany("INSERT OR IGNORE INTO finds VALUES (?,?,?,?,?)",
                           [(name, *row, stamp) for row in records])
            db.execute("INSERT INTO polls VALUES (?,?,?,?)", (name, stamp, len(records), error))
        print(name, len(records), error, flush=True)


def inventory(db, run, panel):
    cutoff = run.get("protocol", {}).get("started_utc")
    # Prospective comparisons require a poll before scouting began.
    sources = ",".join("?" for _ in panel)
    prospective = bool(cutoff and db.execute(
        f"SELECT 1 FROM finds WHERE source IN ({sources}) AND seen<=? LIMIT 1",
        (*panel, cutoff)).fetchone())
    end = cutoff if prospective else now()
    pool = {}
    for identity, published, title, seen in db.execute(
            f"SELECT identity,published,title,seen FROM finds WHERE source IN ({sources}) AND published>=? AND published<? AND seen<=? ORDER BY seen",
            (*panel, run["start"], run["end"]+"Z", end)):
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", published[:10]):
            pool.setdefault(identity, (published, title, seen))
    return prospective, end, pool


def compare(db, folder, panel=PANEL):
    run = json.loads((folder / "results.json").read_text())
    prospective, end, pool = inventory(db, run, panel)
    # Freeze the ranking before reading nominations. Ties prefer newer posts then URL.
    def rank(identity):
        published, title, _ = pool[identity]
        terms = re.findall(r"\b(first|record|discovery|discovers?|proof|approves?|approval|launches?|releases?|breakthrough|solves?|evidence|unveils?|demonstrates?)\b", title.lower())
        return len(set(terms)), published, identity
    shortlist = set(sorted(pool, key=rank, reverse=True)[:10])
    decisions = {(x["engine"],x["rank"]): x for x in json.loads((folder/"merge.json").read_text())}
    result = dict(mode="prospective" if prospective else "retrospective snapshot", feed_urls=len(pool))
    matched, accepted, hits, shortlisted_hits = set(), set(), set(), set()
    result["by_source"] = {}
    for name in panel:
        urls = {i for i, in db.execute("SELECT identity FROM finds WHERE source=? AND published>=? AND published<? AND seen<=?",
                (name,run["start"],run["end"]+"Z",end))} & pool.keys()
        result["by_source"][name] = urls
    for engine, group in run["engines"].items():
        count = 0
        for c in group["candidates"]:
            common = pool.keys() & {key(s["url"]) for s in c["sources"]}
            count += bool(common)
            matched.update(common)
            decision = decisions[engine, c["rank"]]
            if decision["story"] and decision["outcome"] != "rejected":
                accepted.add(decision["story"])
                if common:
                    hits.add(decision["story"])
                    if common & shortlist:
                        shortlisted_hits.add(decision["story"])
        result[engine] = [count, len(group["candidates"])]
    for name, urls in result["by_source"].items():
        result["by_source"][name] = [len(urls & matched), len(urls)]
    result["shortlist_accepted"] = len(shortlisted_hits)
    result.update(matched_urls=len(matched), accepted_matches=len(hits), accepted_total=len(accepted))
    result.update(shortlisted=len(shortlist), shortlist_matches=len(shortlist & matched))
    if prospective:
        result["hours_before_start"] = sorted(round((datetime.fromisoformat(end) -
            datetime.fromisoformat(pool[i][2])).total_seconds()/3600, 2) for i in matched)
    return result


def freeze(db, root, panel=PANEL, suffix=""):
    # A merge can be in progress. Try again next poll if its JSON is incomplete.
    for path in sorted((root / "bench").glob("*/merge.json"))[-7:]:
        out = root / ".experiments" / (path.parent.name + suffix + ".json")
        if out.exists():
            continue
        try:
            result = compare(db, path.parent, panel)
        except (OSError, ValueError, KeyError):
            continue
        if result["mode"] == "prospective":
            out.write_text(json.dumps(result, indent=2) + "\n")


def semantic_pairs(db, folder, panel):
    """For each nomination record its closest feed headline for later manual validation."""
    import sys
    sys.path.insert(0, str(ROOT))
    from semantic import PRIVATE, VERSION, vectors, unit
    run = json.loads((folder / "results.json").read_text())
    prospective, _, pool = inventory(db, run, panel)
    ids = [k for k in pool if pool[k][1]]
    nominations = [(engine, c) for engine, result in run["engines"].items()
                   for c in result["candidates"] if c.get("title")]
    result = {"model":VERSION, "prospective":prospective, "pairs":[]}
    if not ids or not nominations:
        return result
    texts = [pool[k][1] for k in ids] + [c["title"] for _, c in nominations]
    with sqlite3.connect(PRIVATE / "vectors.sqlite", timeout=30) as cache:
        mat = unit(vectors(texts, cache)[0])
    for (engine,c), scores in zip(nominations, mat[len(ids):] @ mat[:len(ids)].T):
        i = int(scores.argmax())
        result["pairs"].append(dict(engine=engine, rank=c["rank"], identity=ids[i],
            cosine=round(float(scores[i]),4), cited=ids[i] in {key(s["url"]) for s in c["sources"]}))
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["poll","report"])
    parser.add_argument("--labs", action="store_true", help="report the independent laboratory panel")
    args = parser.parse_args()
    panel, suffix = (LABS, ".labs") if args.labs else (PANEL, "")
    db = connect(ROOT)
    if args.action == "poll":
        poll(db)
        freeze(db, ROOT)
        freeze(db, ROOT, LABS, ".labs")
        if (ROOT / ".experiments/models/model_quantized.onnx").exists():
            for path in sorted((ROOT / "bench").glob("*/merge.json"))[-7:]:
                for group, tag in ((PANEL, ""), (LABS, ".labs")):
                    saved = ROOT / ".experiments" / (path.parent.name + tag + ".json")
                    pairs = saved.with_suffix(".semantic.json")
                    if saved.exists() and not pairs.exists():
                        pairs.write_text(json.dumps(semantic_pairs(db, path.parent, group), indent=2))
        return
    for row in db.execute("SELECT source,count(*),min(published),max(published),min(seen) FROM finds GROUP BY source"):
        if row[0] in panel:
            print(*row)
    for path in sorted((ROOT/"bench").glob("*/merge.json"))[-30:]:
        saved = ROOT / ".experiments" / (path.parent.name + suffix + ".json")
        result = json.loads(saved.read_text()) if saved.exists() else compare(db,path.parent,panel)
        print(path.parent.name, json.dumps(result))


if __name__ == "__main__":
    main()
