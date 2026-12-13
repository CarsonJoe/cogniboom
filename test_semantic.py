import sqlite3
import unittest

try:
    import numpy as np
    import semantic
except ModuleNotFoundError:
    np = None


@unittest.skipIf(np is None, "Embedding tests need NumPy")
class IndexTest(unittest.TestCase):
    def test_incremental(self):
        cache = sqlite3.connect(":memory:")
        def fake(texts):
            for text in texts:
                yield np.eye(384, dtype=np.float32)[ord(text)]
        blob,n = semantic.vectors(["a","b","a"],cache,fake)
        self.assertEqual(n,2)
        self.assertEqual(len(blob),3*384)
        again,n = semantic.vectors(["b","a"],cache,fake)
        self.assertEqual(n,0)
        self.assertEqual(again,blob[384:])
        edited,n = semantic.vectors(["b","c"],cache,fake)
        self.assertEqual(n,1)
        self.assertEqual(semantic.unit(edited)[1,ord("c")],1)
        cache.close()
