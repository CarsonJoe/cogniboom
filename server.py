#!/usr/bin/env python3
"""Cogniboom inbox: POST any text (a link, a request, anything) -> queued -> headless agent runs it in this repo.
Also queues a scout run every SCOUT_EVERY seconds: an agent searches the web for breakthroughs (prompt: scout.md),
rotating through whichever engines are installed so their finds can be compared (`found_by` in the data).

Bound to localhost; `tailscale serve` exposes it to your tailnet only. Self-check: python3 server.py --test
"""
import json, pathlib, queue, shutil, subprocess, sys, tempfile, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

REPO = pathlib.Path(__file__).resolve().parent
INBOX = REPO / ".inbox"  # one file per message, <ns>.[scout.]<engine>.txt; moved to .inbox/done/ with the reply (gitignored)
PORT = 8787
SCOUT_EVERY = 24 * 3600
# "{msg}" is replaced by the message; otherwise the message goes on stdin.
# claude: files, web, git; no general shell, so a hostile web page can't run commands on the box.
# codex: web search, writes only inside the repo, sandboxed shell. agy: Antigravity CLI.
# Engines that can't push (codex, agy) get their edits committed and pushed by finish() below.
ENGINES = {
    "claude": ["claude", "-p", "--permission-mode", "acceptEdits", "--allowedTools",
               "Read,Edit,Write,Glob,Grep,WebFetch,WebSearch,Bash(git:*)"],
    "codex": ["codex", "--search", "exec", "-s", "workspace-write", "-"],
    # agy: shell commands allowed only inside --sandbox (tested: no network, no writes outside the repo, home hidden),
    # hard stop before the server's own timeout.
    "agy": ["agy", "-p", "{msg}", "--mode", "accept-edits", "--sandbox", "--print-timeout", "50m",
            "--settings", '{"permissions":{"allow":["command(*)"]}}'],
}
jobs = queue.Queue()


def git(*a):
    return subprocess.run(["git", *a], cwd=REPO, capture_output=True, text=True)


def engine_of(name):
    parts = name.split(".")
    return parts[-2] if len(parts) > 2 and parts[-2] in ENGINES else "claude"


def finish(engine, reply):
    """Commit whatever the agent left uncommitted, unless it broke the data file."""
    if not git("status", "--porcelain").stdout.strip():
        return
    try:
        json.loads((REPO / "data" / "events.json").read_text())
    except (OSError, ValueError) as e:
        git("checkout", "--", "."), git("clean", "-fdq", "--", "data")
        print(f"{engine}: discarded edits, events.json invalid: {e}", flush=True)
        return
    line = (reply.splitlines() or ["agent run"])[-1][:72]
    git("add", "-A"), git("commit", "-qm", f"{engine}: {line}"), git("push", "-q")


def run(msg_file):
    msg, engine = msg_file.read_text(), engine_of(msg_file.name)
    git("pull", "--rebase", "-q")  # the owner also pushes from elsewhere
    cmd = [msg if a == "{msg}" else a for a in ENGINES[engine]]
    try:
        r = subprocess.run(cmd, input=None if "{msg}" in ENGINES[engine] else msg,
                           cwd=REPO, capture_output=True, text=True, timeout=3600)
        reply = r.stdout.strip() or r.stderr.strip()[-500:] or "(no output)"
    except subprocess.TimeoutExpired:
        reply = "agent timeout"
    except FileNotFoundError:
        reply = f"{engine} is not installed"
    finish(engine, reply)
    (INBOX / "done" / msg_file.name).write_text(f"{msg}\n\n--- reply ---\n{reply}\n")
    msg_file.unlink()
    print(msg_file.name, "->", reply.splitlines()[-1][:200] if reply else "", flush=True)


def enqueue(body, tag="claude"):
    f = INBOX / f"{time.time_ns()}.{tag}.txt"
    f.write_bytes(body if isinstance(body, bytes) else body.encode())
    jobs.put(f)


def worker():
    while True:
        run(jobs.get())  # one at a time: every run shares one working tree


def scout_due():
    """Engine whose turn it is to scout, or None if the last scout was queued under SCOUT_EVERY ago."""
    scouts = sorted([*INBOX.glob("*.scout.*.txt"), *(INBOX / "done").glob("*.scout.*.txt")], key=lambda f: f.name)
    if scouts and time.time() - int(scouts[-1].name.split(".")[0]) / 1e9 < SCOUT_EVERY:
        return None
    ready = [e for e, cmd in ENGINES.items() if shutil.which(cmd[0])]
    return ready[len(scouts) % len(ready)] if ready else None


def scout_loop():
    while True:
        engine = scout_due()
        if engine:
            enqueue((REPO / "scout.md").read_text().replace("{engine}", engine), f"scout.{engine}")
        time.sleep(3600)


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

    def do_POST(self):  # optional header X-Engine: claude|codex|agy
        n = int(self.headers.get("Content-Length") or 0)
        if not 0 < n <= 20_000:
            return self._send(400, "body must be 1-20000 bytes")
        engine = self.headers.get("X-Engine", "claude")
        if engine not in ENGINES:
            return self._send(400, f"X-Engine must be one of {', '.join(ENGINES)}")
        enqueue(self.rfile.read(n), engine)
        self._send(202, f"queued ({jobs.qsize()} waiting)")

    def do_GET(self):  # recent replies, newest last
        self._send(200, {"waiting": jobs.qsize(), "replies": replies()})


def start():
    (INBOX / "done").mkdir(parents=True, exist_ok=True)
    for f in sorted(INBOX.glob("*.txt")):  # resume anything left from a crash/restart
        jobs.put(f)
    threading.Thread(target=worker, daemon=True).start()


def test():
    global REPO, INBOX
    REPO = pathlib.Path(tempfile.mkdtemp())  # not a git repo: git calls fail harmlessly
    INBOX = REPO / ".inbox"
    (INBOX / "done").mkdir(parents=True)
    (INBOX / "1.txt").write_text("left over from a crash")
    for e in ENGINES:  # stand-ins that echo the message they got, by stdin or argument
        ENGINES[e] = ["echo", "{msg}"] if e == "agy" else ["cat"]
    assert engine_of("1.txt") == "claude" and engine_of("1.scout.codex.txt") == "codex"
    assert engine_of("1.agy.txt") == "agy" and engine_of("1.bogus.txt") == "claude"
    assert scout_due() == "claude"  # no scouts yet: first engine
    (INBOX / "done" / f"{time.time_ns() - SCOUT_EVERY * 2 * 10**9}.scout.claude.txt").write_text("")
    assert scout_due() == "codex"  # one old scout: next engine's turn
    (INBOX / "done" / f"{time.time_ns()}.scout.codex.txt").write_text("")
    assert scout_due() is None  # scouted just now
    (INBOX / "2.agy.txt").write_text("via argv")  # picked up by start(), like a resumed job
    start()
    for _ in range(50):
        if not list(INBOX.glob("*.txt")):
            break
        time.sleep(0.1)
    assert not list(INBOX.glob("*.txt")), "pending message not processed"
    assert {"left over from a crash", "via argv"} <= set(replies()), replies()
    print("ok")


if __name__ == "__main__":
    if "--test" in sys.argv:
        sys.exit(test())
    start()
    threading.Thread(target=scout_loop, daemon=True).start()
    print(f"cogniboom inbox on 127.0.0.1:{PORT}, {jobs.qsize()} resumed", flush=True)
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
