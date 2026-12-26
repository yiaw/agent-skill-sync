<p align="center"><img src="assets/logo.svg" alt="agent-skill-sync logo" width="96"></p>

# agent-skill-sync

Sync AI agent SKILL.md files from GitHub repositories into many `custom-skills/` folders, with hash verification and update checks.

![License MIT](https://img.shields.io/badge/license-MIT-green) ![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue)

Born from a real need: many agents, one shared skill set, installed uniformly everywhere including `references/` folders. Pure Python standard library, no runtime dependencies. Python 3.9 or newer.

## Features

- Check whether a skill in a GitHub repo has an update, without changing any file
- Sync one or more skills into a target folder, optionally with references
- Hash verification so updates are detected, not guessed

## Installation

Not on PyPI yet. Install from GitHub:

```bash
pipx install git+https://github.com/yiaw/agent-skill-sync
# or
pip install git+https://github.com/yiaw/agent-skill-sync
agent-skill-sync --version
```

## Usage

Check for an update in one minute, no configuration:

```bash
git clone https://github.com/yiaw/agent-skill-sync
cd agent-skill-sync
python3 agent_skill_sync.py check --repo obra/superpowers --skill brainstorming
```

Exit code 1 means an update is available, 0 means up to date, 2 means error. Install skills into your folder:

```bash
python3 agent_skill_sync.py sync --repo obra/superpowers \
  --skill brainstorming --skill writing-plans \
  --target custom-skills --include-references
```

`--skill` can be repeated; `--branch` and `--skills-path` are configurable.

## How it works

The tool fetches skill files from the source repo, compares hashes with the local copies, and only writes when content actually changed.

## Limitations

Tests run locally with `python3 -m unittest discover -s tests`; GitHub Actions CI is not active yet.

## License

MIT. See [LICENSE](LICENSE).
