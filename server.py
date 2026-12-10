#!/usr/bin/env python3
"""Cogniboom inbox: POST any text (a link, a request, anything) -> queued -> headless agent runs it in this repo.

Bound to localhost; `tailscale serve` exposes it to your tailnet only. Self-check: python3 server.py --test
"""
import json, pathlib, queue, subprocess, sys, tempfile, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

REPO = pathlib.Path(__file__).resolve().parent
INBOX = REPO / ".inbox"  # one file per message; moved to .inbox/done/ with the agent's reply (gitignored)
PORT = 8787
# The agent owns the repo: files, web, git. No general shell, so a hostile web page can't run commands on the box.
# ponytail: widen to plain "Bash" if it needs to run builds/scripts.
AGENT = ["claude", "-p", "--permission-mode", "acceptEdits", "--allowedTools",
         "Read,Edit,Write,Glob,Grep,WebFetch,WebSearch,Bash(git:*)"]
jobs = queue.Queue()


def run(msg_file):
    msg = msg_file.read_text()
    try:
        r = subprocess.run(AGENT, input=msg, cwd=REPO, capture_output=True, text=True, timeout=1800)
        reply = r.stdout.strip() or r.stderr.strip()[-500:] or "(no output)"
    except subprocess.TimeoutExpired:
        reply = "agent timeout"
    (INBOX / "done" / msg_file.name).write_text(f"{msg}\n\n--- reply ---\n{reply}\n")
    msg_file.unlink()
    print(msg_file.name, "->", reply.splitlines()[-1][:200] if reply else "", flush=True)


def worker():
    while True:
        run(jobs.get())  # one at a time: every run shares one working tree


def replies(n=10):
    return [f.read_text().split("--- reply ---\n")[-1].strip()[:500]
            for f in sorted((INBOX / "done").glob("*.txt"))[-n:]]


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body):
        data = json.dumps(body, indent=1).encode() if not isinstance(body, str) else body.encode()
        self.send_response(code)
        self.send_header("Content-Type", "text/plain; charset=utf-8" if isinstance(body, str) else "application/json")
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):
        n = int(self.headers.get("Content-Length") or 0)
        if not 0 < n <= 20_000:
            return self._send(400, "body must be 1-20000 bytes")
        f = INBOX / f"{time.time_ns()}.txt"
        f.write_bytes(self.rfile.read(n))
        jobs.put(f)
        self._send(202, f"queued ({jobs.qsize()} waiting)")

    def do_GET(self):  # recent replies, newest last
        self._send(200, {"waiting": jobs.qsize(), "replies": replies()})


def start():
    (INBOX / "done").mkdir(parents=True, exist_ok=True)
    for f in sorted(INBOX.glob("*.txt")):  # resume anything left from a crash/restart
        jobs.put(f)
    threading.Thread(target=worker, daemon=True).start()


def test():
    global INBOX, AGENT
    INBOX = pathlib.Path(tempfile.mkdtemp()) / ".inbox"
    (INBOX / "done").mkdir(parents=True)
    (INBOX / "1.txt").write_text("left over from a crash")
    AGENT = ["cat"]  # stands in for the agent: echoes the message it got on stdin
    start()
    for _ in range(50):
        if not list(INBOX.glob("*.txt")):
            break
        time.sleep(0.1)
    assert not list(INBOX.glob("*.txt")), "pending message not processed"
    assert replies() == ["left over from a crash"], replies()
    print("ok")


if __name__ == "__main__":
    if "--test" in sys.argv:
        sys.exit(test())
    start()
    print(f"cogniboom inbox on 127.0.0.1:{PORT}, {jobs.qsize()} resumed", flush=True)
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
