# pqai — notes for Claude

Austin's public notes on Ethereum's PQAI (post-quantum + post-AI) transition.

## Rules

- **`private/` never goes to GitHub.** It is gitignored. Private chats and files Austin drops go there. Do not quote or paraphrase them in public docs unless he says so. Check `git status` before every commit.
- **Private sources:** internal docs, Austin's recorded calls, private chats. Notes on them live only in `private/`. Never use them to change a public doc, a commit message or `RESOURCES.md`, even reworded. A private fact goes public only after a public source says the same thing; then cite the public source. If unsure, ask Austin.
- Never put private details into a web search or any outside request.
- Public things he drops (tweets, posts) get saved in `sources/` and worked into `docs/`.
- **Keep `RESOURCES.md` current.** Any time a source turns out to be good, add it with a one-line note on what it's good for.
- Every claim in `docs/` needs a source link and a date. This topic changes weekly. Say "as of <date>".
- Mark what is decided vs proposed vs someone's guess. Core dev calls decide; blog posts and tweets propose.
- Core dev calls: fetch fresh from forkcast (recipe at the bottom of `docs/calls.md`). Only the last few weeks matter. Summaries are AI-written; check the transcript before stating something as fact.
- When new info contradicts a doc, fix the doc and add a line to `docs/timeline.md`.
- Plain English, short sentences.

## Layout

- `README.md` — the short version and current status
- `docs/` — the understanding, by topic
- `RESOURCES.md` — running list of good sources
- `sources/` — saved public material
- `private/` — gitignored
