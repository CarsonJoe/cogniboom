# Cogniboom

[Methodology and reproducible examples](METHODOLOGY.md) · [Reader guide](about.html) · [Independent experiments](experiments/README.md)

A living ledger of important scientific and technological news, run by agents. Send it anything from your phone:
a post to research and log, or "make the charts bigger". A headless agent on your server does it in this repo and
pushes. Once a day Claude Code, Codex and the Antigravity CLI each scout the web blind, and Claude merges their finds.
Every story is a folder (`ledger/<domain>/<id>/`) with structured facts, a research narrative, and scraped sources.
GitHub Pages serves cogniboom.com, with filters, sourced links between stories and in-browser search.

```
iPhone share sheet / typed message → Shortcut → POST https://opi-desktop.tail64afee.ts.net:8443   (Tailscale only)
  → server.py queues it → `claude -p` in this repo → agent edits, commits, pushes → GitHub Pages
```

| File | Role |
|---|---|
| `server.py` | Inbox, queue, daily scout scheduler, post-run archive + build + push. Self-check: `python3 server.py --test` |
| `CLAUDE.md` | The agents' brief: story format, significance scale, verification ladder, how to research a lead. `AGENTS.md` links to it |
| `ledger/` | One folder per story: `entry.json`, `narrative.md`, `sources/` (scraped, local only). `INDEX.md` is the agents' map |
| `build.py` | Validates every story and compiles `data/index.json` + `ledger/INDEX.md`. Self-check: `python3 build.py --test` |
| `archive.py` | Scrapes cited sources (X posts via fxtwitter, PDFs via pdftotext) and records dead links. Self-check: `--test` |
| `bench.py`, `bench.md` | Finding stage of the daily scout, and the engine benchmark: every engine searches blind in parallel. Results in `bench/<date>/` |
| `scout.md` | Merging stage: Claude turns the candidates into stories and writes `bench/<date>/merge.json` |
| `index.html`, `query.js` | The site and its search syntax. Self-check: `node query.test.mjs` |

## 1. GitHub repo and Pages

```sh
git init -b main && git add -A && git commit -m "init"
gh repo create cogniboom --public --source . --push
gh api -X POST repos/{owner}/cogniboom/pages -f 'source[branch]=main' -f 'source[path]=/'
```

At your domain registrar, point `cogniboom.com` at GitHub Pages: four `A` records to `185.199.108.153`,
`185.199.109.153`, `185.199.110.153` and `185.199.111.153`. Then turn on "Enforce HTTPS" in repo
Settings → Pages. The `CNAME` file is already here.

The repo must be public for free Pages, so your log is public too.

## 2. On opi-desktop

```sh
# push auth is a repo-scoped deploy key: ~/.ssh/cogniboom_deploy, host alias github-cogniboom in ~/.ssh/config
git clone github-cogniboom:CarsonJoe/cogniboom.git ~/cogniboom && cd ~/cogniboom
curl -fsSL https://claude.ai/install.sh | bash && ~/.local/bin/claude   # log in once, then exit
git push --dry-run                                # confirm push auth works without a prompt
python3 server.py --test
~/.local/bin/codex login                          # optional scout; re-run when its token expires
agy                                               # optional: Antigravity CLI, sign in once interactively
```

Every daily scout uses whichever of `claude`, `codex` and `agy` are on the service's PATH (`pdftotext` from poppler for PDFs). To send one message to a
specific engine: `curl -H 'X-Engine: codex' --data "..." localhost:8787`.

Run it as a user service:

```sh
mkdir -p ~/.config/systemd/user
cat > ~/.config/systemd/user/cogniboom.service <<'EOF'
[Unit]
Description=Cogniboom inbox
After=network-online.target

[Service]
WorkingDirectory=%h/cogniboom
Environment=PATH=%h/.local/bin:/usr/local/bin:/usr/bin:/bin
ExecStart=/usr/bin/python3 %h/cogniboom/server.py
Restart=on-failure

[Install]
WantedBy=default.target
EOF
systemctl --user daemon-reload && systemctl --user enable --now cogniboom
sudo loginctl enable-linger $USER           # keep it running when you're logged out
tailscale serve --bg --https=8443 8787     # https://opi-desktop.tail64afee.ts.net:8443 → localhost:8787
journalctl --user -u cogniboom -f           # watch it work
```

From your laptop, quote remote paths so `~` expands on opi: `ssh -t opi@opi-desktop '~/.local/bin/claude'`

## 3. iPhone shortcuts

Tailscale must be connected on the phone.

**Cogniboom** (share sheet): tap ⓘ → turn on **Show in Share Sheet**, accepting **URLs** and **Text**. Then add:
1. **Get Contents of URL**: `https://opi-desktop.tail64afee.ts.net:8443` (https: Tailscale rejects plain http on 8443), Method **POST**, Request Body **File** = **Shortcut Input**
2. **Show Notification**: **Contents of URL**

**Tell Cogniboom** (typed requests): the same two actions, preceded by **Ask for Input** (Text), with the body
set to **Provided Input**. Add it to your home screen, or say "Hey Siri, Tell Cogniboom".

Replies: open `https://opi-desktop.tail64afee.ts.net:8443` in Safari to see the agent's recent one-line replies.

## Notes

- The agent can read, write, browse and run `git`, but has no general shell. That narrows what a hostile web page
  could trick it into, but it isn't a hard sandbox (git options can run commands). For real isolation, run the service
  as a dedicated user that only owns this repo. To let it run builds or scripts, add `Bash` to `AGENT` in `server.py`.
- Messages are saved to `.inbox/` before running, resume after a restart, and keep their replies in `.inbox/done/`.
- Bulk import: `for u in $(cat urls.txt); do curl -s --data "$u" localhost:8787; done`

## Local semantic search

The Orange Pi uses Python 3.10, NumPy, ONNX Runtime 1.23.2 (CPU) and tokenizers 0.21.4.
From the checkout, install missing packages privately and download the pinned files once.

```sh
mkdir -p .experiments/models
python3 -m pip install --target .experiments/packages numpy onnxruntime==1.23.2 tokenizers==0.21.4
rev=751bff37182d3f1213fa05d7196b954e230abad9
for f in tokenizer.json onnx/model_quantized.onnx; do
  curl -fsSL "https://huggingface.co/Xenova/all-MiniLM-L6-v2/resolve/$rev/$f" -o ".experiments/models/${f##*/}"
done
python3 build.py
node search.test.mjs
```

[semantic.py](semantic.py) verifies SHA-256 before inference. The local SQLite cache stores one
int8 vector per version and exact input. Text is truncated to 256 tokens and mean pooled.
The public binary starts with a 32-byte digest of the model version, ordered IDs and input text,
then 384 signed bytes per story. The browser checks the digest and normalizes each row.
Increment VERSION in Python and search.js together when changing representation or preprocessing.
A missing or misaligned index leaves keyword ranking and sourced tree branches available.

- `python3 semantic.py find "description of the result"` returns up to three candidate IDs.
- `python3 semantic.py review 2026-12-12` checks a whole nomination file against today's ledger.
- `python3 experiments/retrieval.py` replays a fixed historical sample using the pre-merge Git snapshot.
- For `python3 semantic.py benchmark`, also download `onnx/model.onnx` from the same revision.

The search model and browser runtime come from Hugging Face and jsDelivr on demand.
Story vectors are served by GitHub Pages. No remote inference endpoint is required.
