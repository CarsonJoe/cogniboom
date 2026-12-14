"""Recompute selection diagnostics from saved blind picks, without using today's ratings."""
import csv
import datetime
import json
from collections import defaultdict


def rows(folder):
    raw = json.loads((folder / "results.json").read_text())
    if folder.name == "2026-12-10":  # Incompatible multidimensional rubric, no significance score.
        return []
    merged = json.loads((folder / "merge.json").read_text())
    scale = raw.get("protocol", {}).get("scale", 5)
    if scale not in (5, 10):
        raise ValueError("invalid significance scale")
    for x in merged:
        if x["outcome"] not in ("new","update","duplicate","rejected"):
            raise ValueError("invalid merge outcome")
        if (x["outcome"] == "rejected") == bool(x["story"]):
            raise ValueError("rejections need a null ID and accepted nominations need an ID")
    decisions = {(x["engine"], x["rank"]): x for x in merged}
    if len(decisions) != len(merged):
        raise ValueError("duplicate decision")
    picks = defaultdict(dict)
    output = []
    for engine, run in raw["engines"].items():
        ranks = [c["rank"] for c in run["candidates"]]
        if len(ranks) > 10 or any(type(r) is not int for r in ranks) or sorted(ranks) != list(range(1,len(ranks)+1)):
            raise ValueError(f"{engine} ranks must run consecutively from 1 through at most 10")
        scores = []
        for c in sorted(run["candidates"], key=lambda c: c["rank"]):
            decision = decisions.pop((engine, c["rank"]))
            score = c["significance"]
            if type(score) is not int or not 1 <= score <= scale:
                raise ValueError("invalid candidate score")
            scores.append(score * (10 // scale))
            if decision["outcome"] != "rejected" and decision["story"]:
                # Several nominations can resolve to one claim. Keep the highest-ranked.
                picks[decision["story"]].setdefault(engine, scores[-1])
        output.append(dict(start=raw["start"], end=raw["end"], engine=engine, scale=scale,
                           seconds=run["seconds"], candidates=len(scores), full=int(len(scores)==10),
                           s6_plus=sum(s >= 6 for s in scores), s8_plus=sum(s >= 8 for s in scores),
                           fifth_pick=scores[4] if len(scores) >= 5 else ""))
    if decisions:
        raise ValueError("unmatched merge decisions")
    for row in output:
        engine = row["engine"]
        found = [p for p in picks.values() if engine in p]
        shared = [p for p in found if len(p) > 1]
        row.update(stories=len(found), shared=len(shared),
                   split_s6=sum(min(p.values()) < 6 <= max(p.values()) for p in shared))
    return output


def write(root, entries):
    errors = []
    results = []
    for f in sorted((root / "bench").glob("*/merge.json")):
        try:
            results.extend(rows(f.parent))
        except (ValueError, KeyError, TypeError, OSError) as error:
            errors.append(f"{f.parent.name} scout audit: {error}")
    if results:
        with (root / "data/audit.csv").open("w", newline="") as out:
            writer = csv.DictWriter(out, fieldnames=results[0], lineterminator="\n")
            writer.writeheader()
            writer.writerows(results)

    # Freeze the first observation separately from mutable editorial state.
    path = root / "data/baseline.json"
    baseline = json.loads(path.read_text()) if path.exists() else {}
    for e in entries:
        if e["id"] in baseline:
            continue
        try:
            lag = (datetime.date.fromisoformat(e["logged"]) - datetime.date.fromisoformat(e["date"])).days
        except (KeyError, TypeError, ValueError):
            errors.append(f"{e['id']}: invalid date or logged")
            continue
        baseline[e["id"]] = {k: e.get(k) for k in (
            "date", "logged", "domain", "kind", "significance", "verification", "readiness", "ai_role", "found_by")}
        baseline[e["id"]].update(lag_days=lag, legacy=e["logged"] < "2026-12-13")
    path.write_text(json.dumps(baseline, indent=1, ensure_ascii=False) + "\n")
    return errors


def review(root, interval=30):
    """Print a bounded check on the last two half-periods at each review boundary."""
    with (root / "data/audit.csv").open() as source:
        runs = [r for r in csv.DictReader(source) if r["scale"] == "10"]
    dates = sorted({r["end"] for r in runs})
    if not dates or len(dates) % interval:
        return
    baseline = json.loads((root / "data/baseline.json").read_text())
    print("# Scout review\n")
    for period in (dates[-interval:-interval//2], dates[-interval//2:]):
        group = [r for r in runs if r["end"] in period]
        print(f"## {period[0]} through {period[-1]}\n")
        for engine in sorted({r["engine"] for r in group}):
            sample = [r for r in group if r["engine"] == engine]
            fields = ("seconds", "candidates", "full", "s6_plus", "s8_plus", "shared", "split_s6")
            totals = [f"{k}={sum(int(r[k]) for r in sample)}" for k in fields]
            print(f"- {engine} runs={len(sample)} " + " ".join(totals))
        for owner in (True, False):
            lags = [e["lag_days"] for e in baseline.values() if period[0] <= e["logged"] <= period[-1]
                    and ("owner" in e["found_by"]) == owner and not e["legacy"]]
            print(f"- {'Owner' if owner else 'Scout'} same-day logs {lags.count(0)}/{len(lags)}")
        print()


if __name__ == "__main__":
    import argparse
    from pathlib import Path
    parser = argparse.ArgumentParser()
    parser.add_argument("--review", action="store_true", required=True)
    parser.parse_args()
    review(Path(__file__).resolve().parent)
