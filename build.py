#!/usr/bin/env python3
"""Compile ledger/ into data/index.json (what the site reads) and ledger/INDEX.md (the agents' map).

Every story is a folder: ledger/<domain>/<id>/ holding entry.json, narrative.md and sources/ (scraped copies,
local only). A story is one claim; stories connect only through sourced, directed links. Invalid entries are reported and left out of the index, so a bad edit
can't break the site. Exit code 1 if any entry is invalid.

Usage: python3 build.py          Self-check: python3 build.py --test
"""
from collections import Counter
from datetime import date
import audit
import json, pathlib, re, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent
KINDS = ["discovery", "capability", "release", "milestone", "adoption", "signal"]
VERIFICATION = ["claim", "corroborated", "documented", "reviewed", "replicated", "disputed", "retracted"]
READINESS = ["research", "prototype", "available", "adopted-niche", "adopted-field", "adopted-mainstream", "adopted-global"]
AI_ROLES = ["unknown", "none", "tool", "major", "autonomous"]
DOMAINS = ["AI", "Biology", "Medicine", "Chemistry", "Materials", "Physics", "Math", "Energy", "Climate", "Space",
           "Computing", "Robotics", "Neuroscience"]
NO_READINESS = ["signal", "milestone"]  # a statement or a first light has no lab-to-market stage
# Links live on the later story and point back: B builds_on A. The reverse (A led to B) is derived, never stored.
LINKS = {"builds_on": "led to", "confirms": "confirmed by", "disputes": "disputed by"}
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def folder_of(e):
    return str(e.get("domain", "")).lower()


def check(e, path, dates):
    errs = []
    need = lambda k, ok, what: ok or errs.append(f"{k}: {what}, got {e.get(k)!r}")
    need("id", path.parent.name == e.get("id"), "must equal the folder name")
    need("kind", e.get("kind") in KINDS, f"one of {KINDS}")
    need("domain", e.get("domain") in DOMAINS, "one of the domains in CLAUDE.md")
    need("domain", path.parent.parent.name == folder_of(e), f"entry must live in ledger/{folder_of(e)}/")
    for field in ("date", "logged", "updated"):
        try:
            date.fromisoformat(e.get(field, ""))
            need(field, DATE.fullmatch(e[field]), "YYYY-MM-DD")
        except (TypeError, ValueError):
            errs.append(f"{field}: expected a calendar date")
    if not errs:
        need("logged", e["date"] <= e["logged"] <= e["updated"], "date <= logged <= updated")
    need("significance_note", isinstance(e.get("significance_note"), str) and e["significance_note"].strip(),
         "give a comparison with prior work")
    need("title", isinstance(e.get("title"), str) and e["title"], "non-empty")
    need("summary", isinstance(e.get("summary"), str) and e["summary"], "non-empty")
    need("significance", type(e.get("significance")) is int and 1 <= e["significance"] <= 10, "1-10")
    need("verification", e.get("verification") in VERIFICATION, f"one of {VERIFICATION}")
    need("readiness", (e.get("readiness") is None if e.get("kind") in NO_READINESS else e.get("readiness") in READINESS),
         f"one of {READINESS} (null allowed for {NO_READINESS})")
    need("ai_role", e.get("ai_role") in AI_ROLES, f"one of {AI_ROLES}")
    need("sources", isinstance(e.get("sources"), list) and e["sources"], "at least one source")
    for k in ("parent", "related"):
        need(k, k not in e, "retired (threads and same_topic are gone); connect stories with sourced `links`")
    urls = {s.get("url") for s in e.get("sources") or []}
    for l in e.get("links", []):
        need("links", l.get("rel") in LINKS and l.get("id") in dates and l.get("id") != e.get("id"),
             f"rel in {list(LINKS)} and the id of another story")
        need("links", l.get("source") in urls, "`source` must be one of this story's source urls, saying so")
        need("links", dates.get(l.get("id"), "") <= str(e.get("date")), "the link lives on the later story")
    need("found_by", isinstance(e.get("found_by"), list) and e["found_by"]
         and all(k in ("owner", "agy", "claude", "codex") for k in e["found_by"]), "a list, e.g. [\"owner\"]")
    return errs


def build(root=ROOT):
    files = sorted((root / "ledger").glob("*/*/entry.json"))
    entries, errors = [], []
    for f in files:
        try:
            entries.append((f, json.loads(f.read_text())))
        except ValueError as ex:
            errors.append(f"{f.relative_to(root)}: invalid JSON: {ex}")
    dates = {e.get("id"): str(e.get("date", "")) for _, e in entries}
    counts = Counter(e.get("id") for _, e in entries)
    good = []
    for f, e in entries:
        errs = check(e, f, dates)
        if counts[e.get("id")] > 1:
            errs.append("duplicate story ID")
        errors += [f"{f.relative_to(root)}: {x}" for x in errs]
        if not errs:
            e["path"] = str(f.parent.relative_to(root))
            good.append(e)
    good.sort(key=lambda e: e["date"], reverse=True)
    (root / "data").mkdir(exist_ok=True)
    (root / "data" / "index.json").write_text(json.dumps(good, indent=1, ensure_ascii=False) + "\n")

    back = {}
    for e in good:
        for l in e.get("links", []):
            back.setdefault(l["id"], []).append((LINKS[l["rel"]], e["id"]))
    lines = ["# Ledger index (generated by build.py; don't edit)", "",
             "One line per story: path | date | kind | significance | verification | readiness | title.",
             "Links are indented beneath: → stored on this story, ← derived from a later one. Search for matching lines before adding anything.", ""]
    for e in good:
        lines.append(f"- {e['path']} | {e['date']} | {e['kind']} | S{e['significance']} | {e['verification']} | {e['readiness'] or '-'} | {e['title']}")
        lines += [f"  → {l['rel'].replace('_', ' ')} {l['id']}" for l in e.get("links", [])]
        lines += [f"  ← {rel} {i}" for rel, i in back.get(e["id"], [])]
    (root / "ledger").mkdir(exist_ok=True)
    (root / "ledger" / "INDEX.md").write_text("\n".join(lines) + "\n")
    errors.extend(audit.write(root, good))
    return good, errors


def test():
    root = pathlib.Path(tempfile.mkdtemp())
    def put(folder, e):
        d = root / "ledger" / folder / e["id"]
        d.mkdir(parents=True)
        (d / "entry.json").write_text(json.dumps(e))
    base = {"significance_note": "test anchor", "updated": "2026-12-04", "logged": "2026-12-03", "date": "2026-12-01", "title": "t", "summary": "s", "domain": "Math", "found_by": ["owner"],
            "significance": 10, "verification": "replicated", "readiness": "research", "ai_role": "major",
            "sources": [{"kind": "primary", "label": "x", "url": "https://x"}]}
    put("math", {**base, "id": "a", "kind": "discovery"})
    put("math", {**base, "id": "b", "kind": "discovery", "date": "2026-12-02", "links": [{"rel": "builds_on", "id": "a", "source": "https://x"}]})
    put("space", {**base, "id": "wrong-folder", "kind": "discovery"})         # domain Math, folder space
    put("math", {**base, "id": "invalid", "kind": "signal", "logged": "2026-02-30", "found_by": []})
    put("math", {**base, "id": "bad", "kind": "discovery", "parent": "a", "significance": 11})
    put("math", {**base, "id": "unsourced", "kind": "discovery", "links": [{"rel": "confirms", "id": "b", "source": "https://y"}]})
    (root / "ledger" / "math" / "broken").mkdir()
    (root / "ledger" / "math" / "broken" / "entry.json").write_text("{")
    good, errors = build(root)
    assert sorted(e["id"] for e in good) == ["a", "b"], [e["id"] for e in good]
    assert any("wrong-folder" in x and "ledger/math/" in x for x in errors), errors
    assert any("bad" in x and "parent" in x for x in errors) and any("bad" in x and "significance" in x for x in errors)
    assert any("unsourced" in x and "source" in x for x in errors) and any("unsourced" in x and "later story" in x for x in errors)
    for field in ("readiness", "logged", "found_by"):
        assert any("invalid/entry" in x and field in x for x in errors), errors
    assert any("broken" in x and "invalid JSON" in x for x in errors)
    index = (root / "ledger" / "INDEX.md").read_text()
    assert "  → builds on a" in index and "  ← led to b" in index, index
    print("ok")


if __name__ == "__main__":
    if "--test" in sys.argv:
        sys.exit(test())
    good, errors = build()
    if not errors and (ROOT / ".experiments/models/model_quantized.onnx").exists():
        try:
            from semantic import publish
            publish(good)
        except Exception as error:
            print(f"Semantic index unavailable, keyword fallback enabled: {error}", file=sys.stderr)
    print(f"{len(good)} entries indexed" + (f", {len(errors)} problems:" if errors else ""))
    for x in errors:
        print("  " + x)
    sys.exit(1 if errors else 0)
