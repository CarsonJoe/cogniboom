import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from experiments import feeds, calibrate


class Experiments(unittest.TestCase):
    def test_anthropic(self):
        item = dict(_type="article", articleType="news", publishedOn="2026-12-10",
                    slug={"current": "example"}, title="A & B")
        chunk = json.dumps([1, "1:" + json.dumps([item, item])])
        data = f"<script>self.__next_f.push({chunk})</script>".encode()
        self.assertEqual(list(feeds.anthropic(data, "research")), [])
        self.assertEqual(list(feeds.anthropic(data, "news")),
                         [("anthropic.com/news/example", "2026-12-10", "A & B")])

    def test_panel(self):
        xml = b'<rdf xmlns="x"><item><link>https://www.nature.com/articles/AbC?utm_medium=x</link><date>2026-12-10</date><title>New result</title></item></rdf>'
        identity, date, title = next(feeds.items(xml))
        self.assertEqual(identity, feeds.key("https://doi.org/10.1038/abc"))
        with self.assertRaises(ValueError):
            list(feeds.items(b"<!DOCTYPE x><x/>"))
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            db = feeds.connect(root)
            folder = root/"bench"/"2026-12-12"
            folder.mkdir(parents=True)
            cutoff = "2026-12-12T12:00:00+00:00"
            for i, hour in enumerate([10, 13]):
                db.execute("INSERT INTO finds VALUES (?,?,?,?,?)",
                           ("nature",identity+str(i), date, title, cutoff.replace("T12", f"T{hour}")))
            candidates = [dict(rank=i,sources=[dict(url="https://doi.org/10.1038/abc"+str(i))]) for i in range(2)]
            raw = dict(start="2026-12-05",end=folder.name,protocol=dict(started_utc=cutoff),
                       engines=dict(codex=dict(candidates=candidates)))
            (folder/"results.json").write_text(json.dumps(raw))
            (folder/"merge.json").write_text(json.dumps([
                dict(engine="codex",rank=i,story=str(i),outcome="new") for i in range(2)]))
            db.execute("INSERT INTO finds VALUES (?,?,?,?,?)",
                       ("deepmind",identity+"1",date,title,cutoff))
            feeds.freeze(db,root,feeds.LABS,".labs")
            labs = json.loads((root/".experiments"/"2026-12-12.labs.json").read_text())
            self.assertEqual(labs["hours_before_start"], [0])
            self.assertEqual(labs["feed_urls"], 1)
            feeds.freeze(db,root)
            report = json.loads((root/".experiments"/"2026-12-12.json").read_text())
            self.assertEqual(report["hours_before_start"], [2])
            self.assertEqual(report["codex"], [1,2])
            self.assertEqual(report["shortlist_accepted"],1)
            db.close()

    def test_masking(self):
        cases = calibrate.sample()
        self.assertEqual(cases.keys(), json.loads(Path(calibrate.__file__).with_name("pilot.json").read_text()).keys())
        with self.assertRaises(ValueError):
            calibrate.score(cases, {})
