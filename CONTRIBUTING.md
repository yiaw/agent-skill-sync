# Contributing

Thanks for trying agent-skill-sync. The most useful contribution right
now is a first-use report: what you ran, what happened, and which part
was confusing. Use the issue template in your language
(`.github/ISSUE_TEMPLATE/first-use-feedback.yml` in English,
`.github/ISSUE_TEMPLATE/umpan-balik.yml` in Indonesian) — issues in
English or Indonesian are both welcome.

## Known rough edge

The README and package metadata are in English, but CLI help and
output messages are still in Indonesian. That is a known gap, not a
bug you caused. If it blocks you, say so in an issue; that feedback
decides how the messages get translated without breaking scripts that
parse the current output.

## Development

Pure Python standard library, no runtime dependencies — please keep it
that way. Requires Python 3.9 or newer.

Run the tests before and after your change:

```bash
python3 -m unittest discover -s tests -v
```

- Add a test for every behavior change; the suite is plain `unittest`.
- Keep `check`, `status`, and `sync --dry-run` write-free: they must
  never modify files.
- Never commit tokens, state files (`skills.json`,
  `.agent-skill-sync-state.json`), or synced skill content.
- Small, focused pull requests with the test output in the description
  are easiest to review.

## Reporting a problem

Include the command you ran, the exit code (`0` up to date, `1` update
available, `2` error), your Python version, and your operating system.
Redact any token before pasting output.
