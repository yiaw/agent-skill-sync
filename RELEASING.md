# Releasing agent-skill-sync-cli to PyPI

The package is not on PyPI yet. The distribution name is
`agent-skill-sync-cli` (the name `agent-skill-sync` already belongs to
an unrelated project); the console command stays `agent-skill-sync`.

Publishing uses PyPI Trusted Publishing (OIDC) via
`.github/workflows/publish.yml`, so no PyPI token is ever stored in
this repo or in GitHub secrets.

## One-time setup (repository owner)

1. Create a PyPI account and enable two-factor authentication.
2. On PyPI, open **Account settings → Publishing** and add a *pending
   publisher* with exactly these values:
   - PyPI project name: `agent-skill-sync-cli`
   - Owner: `yiaw`
   - Repository name: `agent-skill-sync`
   - Workflow name: `publish.yml`
   - Environment name: `pypi`
3. In this GitHub repository, open **Settings → Environments** and
   create an environment named `pypi`. Optionally add yourself as a
   required reviewer so every publish waits for one click.

## Each release

1. Bump `version` in `pyproject.toml` and move the `[Belum rilis]`
   section of `CHANGELOG.md` under the new version with today's date.
2. Run the full test suite: `python -m unittest discover -s tests -v`.
3. Commit, push, and publish a GitHub release tagged `v<version>`.
4. The `Publish to PyPI` workflow runs the tests again, builds the
   wheel and sdist, and uploads them through Trusted Publishing.
5. Verify from a clean environment:

   ```bash
   pipx install agent-skill-sync-cli
   agent-skill-sync --version
   ```

If the workflow fails before the upload step, nothing reaches PyPI;
fix the cause and re-run the workflow from the same release.
