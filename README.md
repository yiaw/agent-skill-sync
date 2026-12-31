<p align="center"><img src="assets/logo.svg" alt="skilos logo" width="96"></p>

# skilos

Sync AI agent SKILL.md files from GitHub repositories into many `custom-skills/` folders, with hash verification and update checks.

![License MIT](https://img.shields.io/badge/license-MIT-green) ![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue)

Born from a real need: many agents, one shared skill set, installed uniformly everywhere including `references/` folders. Pure Python standard library, no runtime dependencies. Python 3.9 or newer.

## Features

- Check whether a skill in a GitHub repo has an update, without changing any file
- Sync one or more skills into a target folder, optionally with references
- Hash verification so updates are detected, not guessed

![skilos demo: sync a skill from GitHub, then check shows it is up to date](docs/demo.svg)

Real output from 18 Dec 2026, not a mockup: one `sync` command
installs the skill, and the `check` after it proves it is current.
See the [detailed guide](README.en.md) for config files, commit
pinning, pruning, and scheduled update checks.

## Installation

Install from PyPI with pipx (recommended):

```bash
pipx install skilos
```

Alternatively, install the latest version directly from GitHub:

```bash
pipx install git+https://github.com/yiaw/skilos
skilos --version
```

## Usage

Check for an update in one minute, no configuration:

```bash
git clone https://github.com/yiaw/skilos
cd skilos
python3 skilos.py check --repo obra/superpowers --skill brainstorming
```

Exit code 1 means an update is available, 0 means up to date, 2 means error. Install skills into your folder:

```bash
python3 skilos.py sync --repo obra/superpowers \
  --skill brainstorming --skill writing-plans \
  --target custom-skills --include-references
```

`--skill` can be repeated; `--branch` and `--skills-path` are configurable.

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

The tool fetches skill files from the source repo, compares hashes with the local copies, and only writes when content actually changed.

## Limitations

Run the tests with `python3 -m unittest discover -s tests`. The
included GitHub Actions workflow runs the same suite on Python 3.9
through 3.13 for every push and pull request. CLI help and output
messages are still in Indonesian; see [CONTRIBUTING.md](CONTRIBUTING.md)
if that blocks you.

## License

MIT. See [LICENSE](LICENSE).
