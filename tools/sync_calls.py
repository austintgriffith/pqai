#!/usr/bin/env python3
"""Download recent core dev call files from Forkcast and rebuild the index.

Usage: python3 tools/sync_calls.py [--since YYYY-MM-DD]
Files land in sources/calls/<series>/<date>_<number>/. Index: sources/calls/INDEX.md.
Everything here is public (forkcast.org). Summaries are AI-written; the transcript is the record.
"""
import json, os, re, sys, urllib.request, datetime

BASE = "https://forkcast.org"
ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "sources", "calls")
FILES = ["config.json", "tldr.json", "key_decisions.json", "transcript_corrected.vtt", "chat.txt"]


# People sometimes paste signed links into the public call chat. Don't keep the tokens.
SECRETS = [
    re.compile(rb"eyJ[A-Za-z0-9_-]{8,}\.eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]+"),
    re.compile(rb"AKIA[0-9A-Z]{16}"),
    re.compile(rb"(X-Amz-(?:Signature|Credential|Security-Token)=)[^&\s]+"),
    re.compile(rb"((?:token|jwt)=)[A-Za-z0-9._-]{20,}"),
]


def scrub(body):
    for i, rx in enumerate(SECRETS):
        body = rx.sub((lambda m: m.group(1) + b"[removed]") if i >= 2 else b"[removed]", body)
    return body


def get(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "calls-sync"})
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.read()
    except Exception:
        return None


def main():
    since = (datetime.date.today() - datetime.timedelta(days=35)).isoformat()
    if "--since" in sys.argv:
        since = sys.argv[sys.argv.index("--since") + 1]
    raw = get(BASE + "/api/calls.json")
    if raw is None:
        sys.exit("could not reach forkcast")
    data = json.loads(raw)
    calls = data if isinstance(data, list) else data.get("calls", [])
    calls = sorted((c for c in calls if c.get("date", "") >= since), key=lambda c: c["date"])
    new = []
    for c in calls:
        d = os.path.join(ROOT, c["type"], f'{c["date"]}_{c["number"]}')
        os.makedirs(d, exist_ok=True)
        for f in FILES:
            path = os.path.join(d, f)
            if os.path.exists(path) and os.path.getsize(path) > 0:
                continue
            body = get(f'{BASE}/artifacts/{c["type"]}/{c["date"]}_{c["number"]}/{f}')
            # Forkcast answers 404 with an HTML page; skip those.
            if body is None or body.lstrip()[:15].lower().startswith((b"<!doctype", b"<html")):
                continue
            with open(path, "wb") as fh:
                fh.write(scrub(body))
            new.append(os.path.relpath(path, ROOT))
    build_index()
    print(f"{len(calls)} calls since {since}; {len(new)} new files")
    for n in new:
        print("  +", n)


def build_index():
    rows = []
    for series in sorted(os.listdir(ROOT)):
        sd = os.path.join(ROOT, series)
        if not os.path.isdir(sd):
            continue
        for call in os.listdir(sd):
            rows.append((call.split("_")[0], series, call))
    rows.sort(reverse=True)
    out = ["# Core dev calls: local index", "",
           "Built by `tools/sync_calls.py` from forkcast.org. Do not edit by hand.",
           "Summaries are AI-written by Forkcast. Check the transcript before stating something as fact.", ""]
    for date, series, call in rows:
        d = os.path.join(ROOT, series, call)
        have = set(os.listdir(d))
        title = f"{series.upper()} #{call.split('_')[1]}"
        tl = {}
        if "tldr.json" in have:
            try:
                tl = json.load(open(os.path.join(d, "tldr.json")))
                title = tl.get("meeting", title)
            except Exception:
                pass
        out.append(f"## {date} — {title}")
        out.append("")
        out.append(f"Folder: `sources/calls/{series}/{call}/` — "
                   + ("transcript: yes" if "transcript_corrected.vtt" in have else "**transcript: not posted yet**")
                   + (", summary: yes" if "tldr.json" in have else ", **summary: not posted yet**"))
        out.append("")
        if tl.get("decisions"):
            out.append("Decisions:")
            for x in tl["decisions"]:
                out.append(f"- [{x.get('timestamp','')}] {x.get('decision','')}")
            out.append("")
        hl = tl.get("highlights") or {}
        if hl:
            out.append("Highlights:")
            for group in hl.values():
                for x in group:
                    out.append(f"- [{x.get('timestamp','')}] {x.get('highlight','')}")
            out.append("")
        if tl.get("action_items"):
            out.append("Action items:")
            for x in tl["action_items"]:
                out.append(f"- {x.get('action','')} ({x.get('owner','')})")
            out.append("")
        if tl.get("targets"):
            out.append("Targets:")
            for x in tl["targets"]:
                out.append(f"- {x.get('target','')}")
            out.append("")
    open(os.path.join(ROOT, "INDEX.md"), "w").write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
