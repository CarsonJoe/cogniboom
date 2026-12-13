#!/usr/bin/env python3
"""Scout benchmark: every engine gets the same prompt (bench.md) and date window, in parallel, each in its own
throwaway copy of the repo with no ledger and no git history, so each searches blind and overlap means something. Writes bench/<end>/results.json with each
engine's candidates, run time, and whether every cited URL actually loads.

The daily scout runs it with days=7, then Claude merges the candidates (scout.md).

Usage on opi: python3 bench.py [days=7] [engine ...]   (run from the repo; takes up to an hour)
"""
import argparse, datetime, json, pathlib, shutil, subprocess, sys, tempfile, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
import server

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140 Safari/537.36"


def url_status(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception as e:  # DNS, timeout, TLS: the link doesn't load
        return type(e).__name__


def run(engine, prompt):
    work = pathlib.Path(tempfile.mkdtemp(prefix=f"bench-{engine}-")) / "repo"
    work.mkdir()
    for name in ("CLAUDE.md", "AGENTS.md", "bench.md"):
        shutil.copyfile(server.REPO / name, work / name)
    subprocess.run(["git", "init", "-q"], cwd=work)  # fresh, empty repo: codex refuses to run outside one
    spec = server.ENGINES[engine]
    cmd = [prompt if a == "{msg}" else a for a in spec]
    t = time.time()
    try:
        r = subprocess.run(cmd, input=None if "{msg}" in spec else prompt, cwd=work,
                           capture_output=True, text=True, timeout=3600)
        reply = (r.stdout.strip() or r.stderr.strip())[-500:]
    except (subprocess.TimeoutExpired, FileNotFoundError) as e:
        reply = type(e).__name__
    seconds = round(time.time() - t)
    try:
        cands = json.loads((work / "candidates.json").read_text())
    except (OSError, ValueError) as e:
        cands, reply = [], f"{reply} | candidates.json unreadable: {e}"
    for c in cands:
        for s in c.get("sources", []):
            s["status"] = url_status(s.get("url", ""))
    shutil.rmtree(work.parent, ignore_errors=True)
    return engine, {"seconds": seconds, "reply": reply, "candidates": cands}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("days", nargs="?", type=int, default=7)
    parser.add_argument("engines", nargs="*")
    parser.add_argument("--end", type=datetime.date.fromisoformat, default=datetime.date.today())
    args = parser.parse_args()
    end = args.end
    start = end - datetime.timedelta(days=args.days)
    engines = args.engines or [e for e, spec in server.ENGINES.items() if shutil.which(spec[0])]
    template = (server.REPO / "bench.md").read_text().replace("{start}", str(start)).replace("{end}", str(end))
    protocol = {"scale": 10, "revision": server.git("rev-parse", "HEAD").stdout.strip(),
                "started_utc": datetime.datetime.now(datetime.timezone.utc).isoformat()}
    with ThreadPoolExecutor(len(engines)) as pool:
        results = dict(pool.map(lambda e: run(e, template.replace("{engine}", e)), engines))
    out = server.REPO / "bench" / str(end) / "results.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists():  # rerunning some engines on the same day: keep the others' results
        results = {**json.loads(out.read_text())["engines"], **results}
    out.write_text(json.dumps({"protocol": protocol, "start": str(start), "end": str(end), "engines": results},
                              indent=2, ensure_ascii=False) + "\n")
    for e, r in results.items():
        ok = sum(1 for c in r["candidates"] for s in c.get("sources", []) if s["status"] == 200)
        n = sum(len(c.get("sources", [])) for c in r["candidates"])
        print(f"{e}: {len(r['candidates'])} candidates, {ok}/{n} links load, {r['seconds']}s")
