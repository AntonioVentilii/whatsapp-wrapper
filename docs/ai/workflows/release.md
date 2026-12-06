# Release a version to PyPI

A release reaches every app that installs the library, so it goes out only when Antonio merges its
pull request. [release-please](https://github.com/googleapis/release-please) writes that pull
request: nobody edits the version or the changelog by hand, except the one changelog line for a
fix merged from a security advisory, below.

1. Every pull request title is a conventional commit whose type is one of the `changelog-sections`
   in [`release-please-config.json`](../../../release-please-config.json). The squash merge makes the
   title the commit on `main`, and [`pr-title.yml`](../../../.github/workflows/pr-title.yml) checks it.
2. On every push to `main`, [`release-please.yml`](../../../.github/workflows/release-please.yml)
   opens or updates a pull request titled `chore(release): vX.Y.Z`. It sets `version=` in
   [`setup.py`](../../../setup.py), updates
   [`.release-please-manifest.json`](../../../.release-please-manifest.json) and writes
   `CHANGELOG.md` from the commits. Below 1.0 a `feat` bumps the patch and a breaking change
   (`feat!: ...`) the minor.
3. Antonio merges that pull request when the release should go out. release-please then tags the
   merge commit `vX.Y.Z` and creates the GitHub release.
4. The tag starts [`publish-to-pypi.yml`](../../../.github/workflows/publish-to-pypi.yml), which
   builds and uploads to PyPI. Check the run is green and the version is on
   https://pypi.org/project/whatsapp-wrapper/.
5. Apps that pin the library (CHaDitt) bump it in their own repository, in their own pull request.

A fix merged from a security advisory lands as "Merge commit from fork", which is not a
conventional commit: release-please leaves it out of the changelog. The advisory names it; add a
line to the release pull request's changelog by hand when one ships.

release-please runs with the token of Antonio's av-automation GitHub App, which must be installed
on this repository: the `RELEASE_BOT_APP_ID` variable (`4365677`) and the `RELEASE_BOT_PRIVATE_KEY`
secret. A tag pushed with the workflow's own `GITHUB_TOKEN` would not start `publish-to-pypi.yml`.
The app is a bypass actor of the `release-tags` ruleset
([`release-tags.json`](../../../.github/rulesets/release-tags.json)), the only one besides admins
allowed to create a `v*` tag.
