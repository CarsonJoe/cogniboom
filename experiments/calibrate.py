"""Generate a fixed masked exercise from paired nominations, or score a saved response."""
import hashlib
import json
import re
import sys
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]


def sample():
    stories = {}
    for day in ("2026-12-11", "2026-12-12"):
        folder = ROOT / "bench" / day
        decisions = {(m["engine"], m["rank"]): m["story"]
                     for m in json.loads((folder / "merge.json").read_text()) if m["story"]}
        for engine, run in json.loads((folder / "results.json").read_text())["engines"].items():
            for c in sorted(run["candidates"], key=lambda x: x["rank"]):
                story = decisions.get((engine, c["rank"]))
                if story:
                    stories.setdefault(story, {}).setdefault(engine, c)
    cases = {}
    for story, picks in stories.items():
        if len(picks) < 2:
            continue
        key = hashlib.sha256(story.encode()).hexdigest()[:6]
        c = picks[sorted(picks)[0]]
        summary = re.sub(r"\b(NASA|ESA|MIT|OpenAI|Anthropic|DeepMind|Google|Harvard|Caltech|Stanford)\b", "[organization]", c["summary"], flags=re.I)
        cases[key] = (c["kind"], summary, {k: v["significance"]*2 for k,v in picks.items()})
    return dict(sorted(cases.items()))


def score(cases, answers):
    if answers.keys() != cases.keys() or not all(type(v) is int and 1 <= v <= 10 for v in answers.values()):
        raise ValueError("Supply one S1–10 score for each case")
    differences = []
    for key, (_, _, grades) in cases.items():
        delta = [answers[key]-v for v in grades.values()]
        differences.append((mean(abs(d) for d in delta), mean(d == 0 for d in delta),
                            mean((answers[key] >= 6) == (v >= 6) for v in grades.values())))
        print(key, answers[key], grades)
    print("Equal weight per case. Mean absolute gap, exact agreement, S6 boundary agreement:",
          *[round(mean(col), 3) for col in zip(*differences)])


if __name__ == "__main__":
    cases = sample()
    if len(sys.argv) == 1:
        for key, (kind, summary, _) in cases.items():
            print(key, kind, summary)
    else:
        score(cases, json.loads(Path(sys.argv[1]).read_text()))
