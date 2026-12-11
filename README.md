# Cogniboom

A personal ledger of major scientific and technological breakthroughs. Send it anything from your phone: a post to
log, or "make the charts bigger". A headless agent on your server does it in this repo and pushes. Once a day a scout
agent also searches the web for breakthroughs you didn't send, rotating Claude Code, Codex and the Antigravity CLI.
GitHub Pages serves the result on cogniboom.com, with in-browser semantic search (transformers.js, no backend).

```
iPhone share sheet / typed message → Shortcut → POST https://opi-desktop.tail64afee.ts.net:8443   (Tailscale only)
  → server.py queues it → `claude -p "<message>"` in this repo → agent edits, commits, pushes → GitHub Pages
```

| File | Role |
|---|---|
| `server.py` | Inbox, queue and daily scout scheduler. Standard library only. Self-check: `python3 server.py --test` |
| `scout.md` | The scout runs' prompt |
| `CLAUDE.md` | The agents' brief, data format and magnitude rubric. `AGENTS.md` links to it for codex |
| `data/`, `index.html`, `query.js` | Dataset, dashboard, search syntax. Self-check: `node query.test.mjs` |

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
~/.local/bin/codex login                          # optional scout engine; re-run when its token expires
agy                                               # optional: Antigravity CLI, sign in once interactively
```

Scouts rotate through whichever of `claude`, `codex` and `agy` are on the service's PATH. To send one message to a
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
