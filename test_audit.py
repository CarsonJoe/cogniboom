import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

import audit


class AuditTests(unittest.TestCase):
    def test_review(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "data").mkdir()
            for day in range(1, 31):
                date = f"2027-01-{day:02}"
                folder = root / "bench" / date
                folder.mkdir(parents=True)
                engines = {}
                decisions = []
                for name, scores in (("codex", [5, 9]), ("agy", [6])):
                    engines[name] = dict(seconds=10, candidates=[
                        dict(rank=i, significance=s) for i, s in enumerate(scores, 1)])
                    decisions.extend(dict(engine=name, rank=i, outcome="update", story="a")
                                     for i in range(1, len(scores)+1))
                (folder / "results.json").write_text(json.dumps(
                    dict(start=date, end=date, engines=engines, protocol={"scale": 10})))
                (folder / "merge.json").write_text(json.dumps(decisions))
            entry = dict(id="a", date=date, logged=date, found_by=["owner"], significance=6)
            self.assertEqual(audit.write(root, [entry]), [])
            bad = dict(start=date,end=date,engines={"agy":dict(seconds=1,candidates=[dict(rank=5,significance=6)])})
            original = (folder / "results.json").read_text()
            (folder / "results.json").write_text(json.dumps(bad))
            with self.assertRaisesRegex(ValueError, "ranks"):
                audit.rows(folder)
            (folder / "results.json").write_text(original)
            self.assertEqual(audit.write(root, [dict(entry, significance=9)]), [])
            self.assertEqual(json.loads((root / "data/baseline.json").read_text())["a"]["significance"], 6)
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                audit.review(root)
            self.assertIn("Owner same-day logs 1/1", output.getvalue())
            self.assertEqual(output.getvalue().count("shared=15 split_s6=15"), 4)
            self.assertIn("codex runs=15 seconds=150 candidates=30", output.getvalue())
