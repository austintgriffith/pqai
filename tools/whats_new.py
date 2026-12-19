#!/usr/bin/env python3
"""Look around and say what changed since the last look.

Usage:
  python3 tools/whats_new.py          report only, changes nothing but new call files and forum texts
  python3 tools/whats_new.py --save   report, then save the new state as the baseline

Run it, read the report, fold what matters into docs/, then run with --save.
Everything it reads is public. State lives in sources/watch/.
"""
import datetime, difflib, hashlib, json, os, re, subprocess, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WATCH = os.path.join(ROOT, "sources", "watch")
EIPS = os.path.join(ROOT, "sources", "eips")
STATE = os.path.join(WATCH, "state.json")
SAVE = "--save" in sys.argv

# Add to these lists as new things start to matter.
REPOS = [
    "ethereum/lean-sphincs",
    "yoavw/bunker_mode_account",
    "ethereum/pq-chain-analysis",
    "rahul-kothari/pq-frames",
    "unattended-backpack/aseity",
    "clawdbotatg/wedgie-pq",
    "clawdbotatg/wedgie-pqsafe",
]
EIP_PRS = [12862, 12845, 12854, 12858, 12853, 12860, 12894, 12892, 12604, 12932, 12975, 12991, 12882, 12983]
PAGES = {
    "ef-plan.txt": "https://pq.ethereum.org/llms-full.txt",
    "hegota-devnet-0.md": "https://notes.ethereum.org/@ethpandaops/hegota-devnet-0/download",
    "hegota-devnet-1.md": "https://notes.ethereum.org/@ethpandaops/hegota-devnet-1/download",
    "forkcast-pqai.json": "https://forkcast.org/api/pqai.json",
    "lean-sphincs-README.md": "https://raw.githubusercontent.com/ethereum/lean-sphincs/main/README.md",
}
FORUMS = {
    "ethresear.ch": "https://ethresear.ch",
    "ethereum-magicians.org": "https://ethereum-magicians.org",
}
FORUM_DIR = os.path.join(ROOT, "sources", "forums")
WORDS = re.compile(
    r"quantum|\bpq\b|pqai|sphincs|xmss|\blean|hash-based|frame|8141|7851|8151|8298|8483|8288|"
    r"hegot|izar|bn254|ecrecover|lattice|ml-dsa|falcon|aggregation|orbit|gasper", re.I)

# A new forum post whose title has none of WORDS still counts if its text has two of these.
BODY_WORDS = re.compile(
    r"post-quantum|quantum-safe|pqai|sphincs|xmss|leanvm|leansig|hash-based sig|ml-dsa|"
    r"hegot|\bizar\b|bn254|eip-8141|eip-8288", re.I)

out = []


def say(s=""):
    out.append(s)
    print(s)


def get(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "whats-new"})
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.read().decode("utf-8", "replace")
    except Exception as e:
        return None


def gh(*args):
    try:
        r = subprocess.run(["gh", *args], capture_output=True, text=True, timeout=90)
        return json.loads(r.stdout) if r.returncode == 0 and r.stdout.strip() else None
    except Exception:
        return None


def show_diff(old, new, name, limit=60):
    lines = [l for l in difflib.unified_diff(old.splitlines(), new.splitlines(), "saved", "live", lineterm="", n=0)
             if not l.startswith(("---", "+++"))]
    plus = sum(1 for l in lines if l.startswith("+"))
    minus = sum(1 for l in lines if l.startswith("-"))
    say(f"  {name}: +{plus} -{minus} lines")
    for l in lines[:limit]:
        say("    " + l[:220])
    if len(lines) > limit:
        say(f"    ... {len(lines) - limit} more diff lines")


def forum_ids_in_docs(host):
    """Thread ids of this forum that the docs already link to. Those get watched for replies."""
    files = [os.path.join(ROOT, f) for f in ("RESOURCES.md", "INDEX.md", "README.md")]
    docs = os.path.join(ROOT, "docs")
    files += [os.path.join(docs, f) for f in os.listdir(docs) if f.endswith(".md")]
    ids = set()
    for f in files:
        if os.path.exists(f):
            ids |= set(re.findall(re.escape(host) + r"/t/(?:[^/\s)]+/)?(\d+)", open(f).read()))
    return ids


def forum_text(base, tid):
    """Whole thread as plain text, opening post and replies."""
    parts = []
    for page in range(1, 6):
        raw = get(f"{base}/raw/{tid}?page={page}")
        if not raw or not raw.strip():
            break
        parts.append(raw)
    return "\n".join(parts)


def forum_save(name, base, t, text):
    os.makedirs(FORUM_DIR, exist_ok=True)
    head = f'# {t["title"]}\n\n{base}/t/{t["id"]} , fetched {datetime.date.today().isoformat()}, {t.get("posts_count", "?")} posts\n\n'
    open(os.path.join(FORUM_DIR, f'{name}-{t["id"]}.md'), "w").write(head + text)


def forums(st, new):
    """New PQ threads (by title or by text) and new replies on threads the docs link to.

    The text of every hit is saved in sources/forums/ so it can be read locally.
    """
    say("\n## Research forums")
    for name, base in FORUMS.items():
        top = st.get("forum", {}).get(name, 0)
        counts = dict(st.get("threads", {}).get(name, {}))
        created, active = {}, {}
        for page in range(6):  # newest first, back to the last thread we saw
            raw = get(f"{base}/latest.json?order=created&page={page}")
            got = json.loads(raw).get("topic_list", {}).get("topics", []) if raw else []
            got = [t for t in got if not t.get("pinned")]
            created.update({t["id"]: t for t in got})
            if not got or not top or min(t["id"] for t in got) <= top:
                break
        for page in range(2):  # most recently replied to
            raw = get(f"{base}/latest.json?page={page}")
            for t in (json.loads(raw).get("topic_list", {}).get("topics", []) if raw else []):
                active[t["id"]] = t
        if not created and not active:
            say(f"  {name}: could not fetch")
            continue
        quiet = True
        for t in sorted((t for t in created.values() if top and t["id"] > top), key=lambda t: t["id"]):
            text = None
            hit = WORDS.search(t.get("title", "") + " " + " ".join(str(x) for x in t.get("tags") or []))
            if not hit:
                text = forum_text(base, t["id"])
                hit = len(BODY_WORDS.findall(text[:20000])) >= 2
            if hit:
                quiet = False
                say(f'  NEW {base}/t/{t["id"]} {t.get("created_at", "")[:10]} {t["title"][:110]}')
                forum_save(name, base, t, text if text is not None else forum_text(base, t["id"]))
                counts[str(t["id"])] = t.get("posts_count", 1)
        for tid in sorted(set(counts) | forum_ids_in_docs(name), key=int):
            t = active.get(int(tid)) or created.get(int(tid))
            if not t:
                continue
            n, old = t.get("posts_count", 0), counts.get(str(tid))
            if old is not None and n > old:
                quiet = False
                say(f'  {n - old} new replies: {base}/t/{tid} {t["title"][:100]}')
                forum_save(name, base, t, forum_text(base, tid))
            counts[str(tid)] = n
        if not top:
            say(f"  {name}: first look")
        elif quiet:
            say(f"  {name}: none new")
        if created:
            new.setdefault("forum", {})[name] = max(top, max(created))
        new.setdefault("threads", {})[name] = counts


def main():
    os.makedirs(WATCH, exist_ok=True)
    st = json.load(open(STATE)) if os.path.exists(STATE) else {}
    new = dict(st)
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    say(f"# What's new, {now}")
    say(f"Last saved look: {st.get('saved', 'never')}")

    say("\n## Core dev calls")
    r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "sync_calls.py")], capture_output=True, text=True)
    say("  " + (r.stdout.strip() or r.stderr.strip() or "no output").replace("\n", "\n  "))

    say("\n## Hegotá board (Forkcast)")
    raw = get("https://forkcast.org/api/eips.json")
    if raw is None:
        say("  could not reach forkcast")
    else:
        board = {}
        for e in json.loads(raw).get("eips", []):
            for f in e.get("forkRelationships", []):
                h = f.get("statusHistory") or []
                if h and f.get("forkName") in ("Hegota", "Glamsterdam"):
                    board[f'{f["forkName"]} {e["id"]}'] = f'{h[-1].get("status")} ({h[-1].get("call", "?")}, {h[-1].get("date", "?")})'
        old = st.get("board", {})
        changed = [(k, old.get(k), v) for k, v in sorted(board.items()) if old.get(k) != v]
        gone = [k for k in old if k not in board]
        if not old:
            say(f"  first look: {len(board)} rows saved as the baseline")
        elif not changed and not gone:
            say("  no change")
        for k, a, b in changed if old else []:
            say(f"  {k}: {a or 'new'} -> {b}")
        for k in gone:
            say(f"  {k}: removed (was {old[k]})")
        new["board"] = board

    say("\n## EIP texts")
    quiet = True
    for f in sorted(os.listdir(EIPS)):
        m = re.match(r"eip-(\d+)\.md$", f)
        if not m:
            continue
        live = get(f"https://raw.githubusercontent.com/ethereum/EIPs/master/EIPS/{f}")
        if live is None:
            say(f"  {f}: could not fetch")
            quiet = False
            continue
        saved = open(os.path.join(EIPS, f)).read()
        if live.strip() != saved.strip():
            quiet = False
            show_diff(saved, live, f)
            if SAVE:
                open(os.path.join(EIPS, f), "w").write(live)
    if quiet:
        say("  no change")

    say("\n## Pages")
    for name, url in PAGES.items():
        live = get(url)
        path = os.path.join(WATCH, name)
        if live is None:
            say(f"  {name}: could not fetch")
            continue
        if name.endswith(".json"):
            try:
                d = json.loads(live)
                d.pop("generatedAt", None)
                live = json.dumps(d, indent=1, sort_keys=True, ensure_ascii=False)
            except Exception:
                pass
        if not os.path.exists(path):
            say(f"  {name}: first look, saved")
            open(path, "w").write(live)
        elif open(path).read().strip() != live.strip():
            show_diff(open(path).read(), live, name, limit=40)
            if SAVE:
                open(path, "w").write(live)
        else:
            say(f"  {name}: no change")

    say("\n## Repos")
    heads = st.get("heads", {})
    for repo in REPOS:
        commits = gh("api", f"repos/{repo}/commits?per_page=30")
        if not commits:
            say(f"  {repo}: could not read")
            continue
        last = heads.get(repo)
        fresh = []
        for c in commits:
            if c["sha"] == last:
                break
            fresh.append(c)
        if last is None:
            say(f"  {repo}: first look, head {commits[0]['sha'][:7]}")
        elif not fresh:
            say(f"  {repo}: no change ({last[:7]})")
        else:
            say(f"  {repo}: {len(fresh)}{'+' if len(fresh) == len(commits) else ''} new commits")
            for c in fresh[:12]:
                say(f"    {c['sha'][:7]} {c['commit']['author']['date'][:10]} {c['commit']['message'].splitlines()[0][:110]}")
        new.setdefault("heads", {})[repo] = commits[0]["sha"]

    say("\n## Watched EIP pull requests")
    prs = st.get("prs", {})
    quiet = True
    for n in EIP_PRS:
        p = gh("pr", "view", str(n), "--repo", "ethereum/EIPs", "--json", "state,title,updatedAt,isDraft")
        if not p:
            say(f"  #{n}: could not read")
            continue
        cur = f'{p["state"]}{" draft" if p.get("isDraft") else ""}'
        old = prs.get(str(n), {})
        if old.get("state") != cur or old.get("updated") != p["updatedAt"]:
            quiet = False
            say(f'  #{n} {p["title"][:80]}: {old.get("state", "new")} -> {cur}, updated {p["updatedAt"][:10]}')
        new.setdefault("prs", {})[str(n)] = {"state": cur, "updated": p["updatedAt"]}
    if quiet:
        say("  no change")

    say("\n## New EIP pull requests touching PQ")
    since = st.get("saved_date", (datetime.date.today() - datetime.timedelta(days=3)).isoformat())
    found = gh("pr", "list", "--repo", "ethereum/EIPs", "--state", "all", "--limit", "60",
               "--search", f"created:>={since}", "--json", "number,title,state,createdAt") or []
    seen_prs = set(st.get("seen_prs", []))
    hits = [p for p in found if WORDS.search(p["title"]) and p["number"] not in seen_prs]
    new["seen_prs"] = sorted(seen_prs | {p["number"] for p in found})[-400:]
    for p in hits:
        say(f'  #{p["number"]} {p["state"]} {p["createdAt"][:10]} {p["title"][:110]}')
    if not hits:
        say("  none new")

    say("\n## Call agendas (ethereum/pm)")
    seen = set(st.get("pm", []))
    issues = gh("issue", "list", "--repo", "ethereum/pm", "--state", "all", "--limit", "40", "--json", "number,title,createdAt") or []
    fresh = [i for i in issues if i["number"] not in seen]
    for i in (fresh if seen else []):
        say(f'  #{i["number"]} {i["createdAt"][:10]} {i["title"][:110]}')
    if not seen:
        say(f"  first look: {len(issues)} issues saved as the baseline")
    elif not fresh:
        say("  none new")
    new["pm"] = sorted(seen | {i["number"] for i in issues})

    forums(st, new)

    say("\n## Not covered by this script")
    say("  X posts (needs Austin's browser), Austin's recorded calls (scribe), company blogs.")

    if SAVE:
        new["saved"] = now
        new["saved_date"] = datetime.date.today().isoformat()
        json.dump(new, open(STATE, "w"), indent=1, sort_keys=True)
        say("\nSaved as the new baseline.")
    else:
        say("\nNot saved. After folding this into docs/, run again with --save.")
    open(os.path.join(WATCH, "last-report.md"), "w").write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
