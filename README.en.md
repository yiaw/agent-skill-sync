# skilos

[Overview](README.md) · [Detailed guide](README.en.md)

Sync AI agent skills from GitHub repositories into many
`custom-skills/` folders at once, so every agent runs the same,
current skill version, and updates are detected instead of guessed.

Built from a real need: many agents, one shared skill set that must
stay identical everywhere, including each skill's `references/` folder.

Pure Python standard library, no runtime dependencies.
Requires Python 3.9 or newer.

![skilos demo: sync a skill from GitHub, then check shows it is up to date](https://raw.githubusercontent.com/yiaw/skilos/main/docs/demo.svg)

Real output from 18 Dec 2026, not a mockup: one `sync` command
installs the skill, the `check` after it proves it is current.

## Install

Install from PyPI with pipx (recommended):

```bash
pipx install skilos
```

Alternatively, install the latest version directly from GitHub:

```bash
pipx install git+https://github.com/yiaw/skilos
skilos --version
```

## Try it in a minute, no config file

Check whether the `brainstorming` skill from
[obra/superpowers](https://github.com/obra/superpowers) has an
update, without changing any file:

```bash
skilos check --repo obra/superpowers --skill brainstorming
```

Exit code `1` means an update is available, `0` means up to date,
`2` means error. Install it into your `custom-skills/` folder:

```bash
skilos sync --repo obra/superpowers \
  --skill brainstorming --skill writing-plans \
  --target custom-skills --include-references
```

`--skill` can be repeated; `--branch` and `--skills-path` cover
repositories with a different layout. For reproducible results, pin
a source to one commit with `--pin <full-40-character-commit-sha>`:
`check` then compares what is installed against that pin, not
against the branch's latest commit.

## Config file, many sources and targets

Copy the example config and adjust repositories, skills, and target
folders:

```bash
cp skills.example.json skills.json
skilos check --config skills.json          # update check, writes nothing
skilos status --config skills.json         # installed vs latest
skilos sync --config skills.json --dry-run # per-file hash diff
skilos sync --config skills.json           # download and save state
skilos status --config skills.json --json  # machine-readable
```

Each source accepts `repo` (`owner/name`), `branch`, `skills_path`,
`skills`, `include_references`, and an optional `pin` (full commit
SHA). Targets are named folders; state and reports are kept per
target. See `skills.example.json` for a complete example using
[obra/superpowers](https://github.com/obra/superpowers) and
[miqdadbadjuber/anti-slop](https://github.com/miqdadbadjuber/anti-slop).

## Dogfood

skilos keeps its author's own agent skills in sync. Real output,
31 Dec 2026, syncing two skills into the live `custom-skills/`
folder used by the author's agents, then checking again:

```text
$ skilos sync --repo obra/superpowers --skill brainstorming \
    --skill writing-plans --target ~/workspace/custom-skills \
    --include-references
[tujuan-1] obra/superpowers@main: 2 skill, 2 file (0 baru, 2 berubah,
0 sama, 0 dihapus), 28014 byte, commit 522986dabe61
$ skilos check --repo obra/superpowers --skill brainstorming \
    --skill writing-plans --target ~/workspace/custom-skills
[tujuan-1] obra/superpowers@main: sudah terbaru (522986dabe61)
```

## How it works

1. The latest commit of each source repository is checked through
   the GitHub API, or the pinned commit is used as-is.
2. `SKILL.md` and `references/` files are downloaded from
   `raw.githubusercontent.com`; the references listing comes from
   the API. Empty files and unsafe paths are rejected.
3. Everything is downloaded before anything is written or deleted,
   so a failed download never leaves a target half-synced.
4. Files are written atomically; unchanged hashes are not rewritten.
   Files recorded in state but gone upstream are deleted and
   reported. Your own files, never recorded in state, are untouched.
5. SHA-256 hashes and sizes are recorded per target, so uniformity
   across agents is provable, not claimed.
6. `check`, `status`, and `sync --dry-run` write nothing.

## Scheduled update checks

`examples/cek-update.sh` wraps `check` for cron: silent when up to
date, prints a report only when an update exists, errors go to
stderr. It never installs anything on its own; read the new skill
content first, then run `sync` yourself.

## Honest limits

- This syncs files; it does not guarantee your agent runtime loads
  the skills. Verified: files exist, are non-empty, hashes recorded.
- The GitHub API allows 60 requests/hour per IP without a token.
  Set `GITHUB_TOKEN` in the environment to raise the limit; the
  token is never stored by this tool.
- Skill content is instructions for your agent. Only sync from
  repositories you trust, and read the content before using it.
- Private repositories are not tested yet; do not rely on them.
- No outside users are recorded yet. If you try it, an issue about
  the confusing parts is the feedback most needed right now.

## Development

```bash
python3 -m unittest discover -s tests -v
```

History in [CHANGELOG.md](CHANGELOG.md), direction in
[ROADMAP.md](ROADMAP.md). MIT license, see `LICENSE`.
