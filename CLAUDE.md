# pqai — notes for Claude

Austin's public notes on Ethereum's PQAI (post-quantum + post-AI) transition.

**Start every session with the two indexes below. They are loaded automatically.**

@INDEX.md
@private/INDEX.md

## Rules

- **`private/` never goes to GitHub.** It is gitignored. Private chats and files Austin drops go there. Do not quote or paraphrase them in public docs unless he says so. Check `git status` before every commit.
- **Private sources:** internal docs, Austin's recorded calls, private chats. Notes on them live only in `private/`. Never use them to change a public doc, a commit message or `RESOURCES.md`, even reworded. A private fact goes public only after a public source says the same thing; then cite the public source. If unsure, ask Austin.
- Never put private details into a web search or any outside request.
- Public things he drops (tweets, posts) get saved in `sources/` and worked into `docs/`.
- **Keep `RESOURCES.md` current.** Any time a source turns out to be good, add it with a one-line note on what it's good for.
- Every claim in `docs/` needs a source link and a date. This topic changes weekly. Say "as of <date>".
- Mark what is decided vs proposed vs someone's guess. Core dev calls decide; blog posts and tweets propose.
- **Core dev calls are stored locally. Answer from them, don't crawl first.** Transcripts, chats and summaries live in `sources/calls/`; the index is `sources/calls/INDEX.md`. At the start of every session run `python3 tools/sync_calls.py` (it only downloads what is new), read the new entries, fold them into `docs/calls.md` and the other docs, commit. Summaries are AI-written; check the transcript before stating something as fact. If the secret scanner flags a transcript line, read the line; add it to `.gitleaksignore` only if it is plainly a spoken sentence.
- **Keep up with every PQ-relevant call (ACDE, ACDC, ACDT, PQ breakouts), the same day.** Don't wait for Forkcast: when the recording is on `@EthereumProtocol` (usually 1–2 h after), `yt-dlp` the audio, convert with `/opt/homebrew/Cellar/ffmpeg-full/*/bin/ffmpeg` (plain `ffmpeg` is broken), transcribe with `whisper-cli -m ~/whisper-models/ggml-large-v3-turbo.bin`, save in `sources/calls/<series>/<date>_<n>/` with a README (see ACDT #108). Write each call in `docs/calls.md` as: **decisions** (with "no objection" / "for now" / "pending formal" as said), **the arguments on each side, by name**, and **why** it went that way, with `[m:ss]` timestamps. Then update scope, FACTS, timeline, INDEX. Swap in Forkcast's files when they land.
- **Keep the calls on Austin's EF Google Calendar.** Each session compare `gh issue list --repo ethereum/pm` with his calendar (his browser) and add or move events. No guests.
- **When Austin says "look around" or "what's new":** run `python3 tools/whats_new.py`. It syncs calls and reports changes in the Hegotá board, the saved EIP texts, the EF plan page, the devnet spec, the key repos, EIP pull requests, call agendas and the research forums. Read the report, fold what matters into `docs/`, then run it with `--save`. It does not cover X or his recorded calls; check those too. Add new repos, pages or pull requests to the lists at the top of the script.
- Same habit for private sources: at session start check Austin's recorded calls for new PQ meetings and save transcripts and notes to `private/calls/`. Digest: `private/calls/SUMMARY.notes.md`.
- When new info contradicts a doc, fix the doc and add a line to `docs/timeline.md`.
- Key numbers and dates live in `FACTS.md`. Change them there first, list the old value in its "Old values" column, then run `python3 tools/check_docs.py` before committing.
- Plain English, short sentences.

## Layout

- `INDEX.md` — read first: current state, next dates, where everything is. Keep it current.
- `private/INDEX.md` — index of private material (gitignored)
- `README.md` — the short version and current status
- `docs/` — the understanding, by topic
- `RESOURCES.md` — running list of good sources
- `sources/` — saved public material (`sources/calls/` = core dev call transcripts + index)
- `tools/sync_calls.py` — pulls new call files from Forkcast and rebuilds the index
- `private/` — gitignored
