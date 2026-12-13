"""Replay Dec 12 nominations against the committed pre-merge ledger."""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from semantic import ROOT, PRIVATE, vectors, unit, document
import sqlite3
import numpy as np


def replay():
    folder = ROOT / "bench/2026-12-12"
    decisions = {(x["engine"], x["rank"]): x["story"]
                 for x in json.loads((folder / "merge.json").read_text()) if x["outcome"] != "rejected"}
    entries = json.loads(subprocess.check_output(["git","show","d29a102:data/index.json"], cwd=ROOT))
    ids = [e["id"] for e in entries]
    runs = json.loads((folder / "results.json").read_text())["engines"]
    pairs = [(document(c), decisions[(engine, c["rank"])]) for engine,r in runs.items()
             for c in r["candidates"] if decisions.get((engine, c["rank"])) in ids]
    with sqlite3.connect(PRIVATE / "vectors.sqlite") as db:
        corpus = unit(vectors([document(e) for e in entries],db)[0])
        queries = unit(vectors([t for t,_ in pairs],db)[0])
    ranks = [list(np.argsort(-s)).index(ids.index(target))+1
             for s,(_,target) in zip(queries @ corpus.T, pairs)]
    print(len(ids), "existing stories,",len(pairs),"nominations for",len({t for _,t in pairs}),"targets")
    for k in (1,3):
        print("Top",k,sum(r<=k for r in ranks),"/",len(ranks))


if __name__ == "__main__":
    replay()
