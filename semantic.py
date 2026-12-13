"""Offline ledger vectors and human-reviewed candidate matching."""
import argparse
import hashlib
import json
from pathlib import Path
import sqlite3
import sys
import time

ROOT = Path(__file__).resolve().parent
PRIVATE = ROOT / ".experiments"
MODEL = PRIVATE / "models"
REV = "751bff37182d3f1213fa05d7196b954e230abad9"
VERSION = "mini-v1:" + REV
WEIGHTS = "model_quantized.onnx"
CHECKSUMS = {
    "model_quantized.onnx": "afdb6f1a0e45b715d0bb9b11772f032c399babd23bfc31fed1c170afc848bdb1",
    "model.onnx": "759c3cd2b7fe7e93933ad23c4c9181b7396442a2ed746ec7c1d46192c469c46e",
    "tokenizer.json": "da0e79933b9ed51798a3ae27893d3c5fa4a201126cef75586296df9b4d2c62a0",
}
sys.path.insert(0, str(PRIVATE / "packages"))
import numpy as np


def document(e):
    return f"{e['title']}. {e['summary']} {e['kind']} {e['domain']}"


def encode(texts, weights=WEIGHTS):
    import onnxruntime as ort
    from tokenizers import Tokenizer
    for name in (weights, "tokenizer.json"):
        if hashlib.sha256((MODEL / name).read_bytes()).hexdigest() != CHECKSUMS[name]:
            raise ValueError(f"Unexpected {name}")
    tok = Tokenizer.from_file(str(MODEL / "tokenizer.json"))
    tok.enable_truncation(max_length=256)
    tok.no_padding()
    opts = ort.SessionOptions()
    opts.intra_op_num_threads = 4
    session = ort.InferenceSession(str(MODEL / weights), opts, providers=["CPUExecutionProvider"])
    for text in texts:
        tokens = tok.encode(text)
        inputs = dict(input_ids=tokens.ids, attention_mask=tokens.attention_mask, token_type_ids=tokens.type_ids)
        hidden = session.run(None, {x.name: np.array([inputs[x.name]], dtype=np.int64)
                                    for x in session.get_inputs()})[0]
        v = hidden[0].mean(axis=0)
        if v.shape != (384,) or not np.isfinite(v).all() or not np.any(v):
            raise ValueError("Invalid model output")
        yield v / np.linalg.norm(v)


def vectors(texts, cache, encoder=encode):
    keys = [hashlib.sha256((VERSION + "\0" + t).encode()).digest() for t in texts]
    cache.execute("CREATE TABLE IF NOT EXISTS vectors (id BLOB PRIMARY KEY, vec BLOB)")
    stored = {}
    missing = {}
    for k,t in zip(keys,texts):
        row = cache.execute("SELECT vec FROM vectors WHERE id=?", (k,)).fetchone()
        if row:
            stored[k] = row[0]
        else:
            missing[k] = t
    if missing:
        for k,v in zip(missing, encoder(missing.values()), strict=True):
            blob = np.rint(v * (127 / np.abs(v).max())).astype(np.int8).tobytes()
            cache.execute("INSERT OR IGNORE INTO vectors VALUES (?,?)", (k, blob))
            stored[k] = blob
        cache.commit()
    return b"".join(stored[k] for k in keys), len(missing)


def unit(blob):
    m = np.frombuffer(blob, dtype=np.int8).reshape(-1,384).astype(np.float32)
    return m / np.linalg.norm(m, axis=1, keepdims=True)


def publish(entries):
    texts = [document(e) for e in entries]
    manifest = [VERSION, [[e["id"], t] for e,t in zip(entries,texts)]]
    digest = hashlib.sha256(json.dumps(manifest, ensure_ascii=False, separators=(",",":")).encode()).digest()
    with sqlite3.connect(PRIVATE / "vectors.sqlite") as cache:
        blob, count = vectors(texts, cache)
    if len(blob) != len(entries)*384:
        raise ValueError("Invalid vector size")
    path = ROOT / "data/vectors.bin"
    temp = path.with_suffix(".tmp")
    temp.write_bytes(digest + blob)
    temp.replace(path)
    print(f"{len(entries)} vectors, {count} encoded")


def review(entries, queries):
    with sqlite3.connect(PRIVATE / "vectors.sqlite") as cache:
        corpus = unit(vectors([document(e) for e in entries], cache)[0])
        targets = unit(vectors(list(queries.values()), cache)[0])
    for name, scores in zip(queries, targets @ corpus.T):
        print(name, *[f"{scores[i]:.2f} {entries[i]['id']}" for i in np.argsort(-scores)[:3]])


def benchmark(entries):
    texts = [document(e) for e in entries]
    for w in ("model.onnx", WEIGHTS):
        start = time.monotonic()
        mat = np.array(list(encode(texts, w)))
        print(w, len(mat), round(time.monotonic()-start,3), "seconds", flush=True)
        if w == "model.onnx":
            ref = mat
    print("Mean cosine vs fp32", (ref * mat).sum(1).mean())


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["build", "find", "review", "benchmark"])
    parser.add_argument("value", nargs="?")
    args = parser.parse_args()
    entries = json.loads((ROOT / "data/index.json").read_text())
    if args.action == "build":
        publish(entries)
    elif args.action == "benchmark":
        benchmark(entries)
    elif args.action == "review":
        from datetime import date
        folder = ROOT / "bench" / date.fromisoformat(args.value).isoformat()
        runs = json.loads((folder / "results.json").read_text())["engines"]
        review(entries, {f"{engine}/{c['rank']}": document(c) for engine,run in runs.items()
                         for c in run["candidates"]})
    else:
        review(entries, {"Possible matches": args.value or sys.stdin.read()})
