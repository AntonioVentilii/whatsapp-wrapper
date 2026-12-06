# Governance

## Truth hierarchy

Highest wins:

1. The code on `main`.
2. CI: the workflows under [`.github/workflows/`](../../.github/workflows/).
3. `CODEOWNERS` (none yet: Antonio reviews everything).
4. These pages.
5. [`AGENTS.md`](../../AGENTS.md) and the code standard.
6. Tool layers: [`CLAUDE.md`](../../CLAUDE.md) and any other.

A contradiction is a bug in the lower source: stop and ask, or fix the lower one in its own change.

## Protected paths

Read freely; change only when the task asks for it.

| Path | Why |
| ---- | --- |
| `version=` in `setup.py`, `.release-please-manifest.json`, `CHANGELOG.md` | The release number and its notes: release-please writes them in its release pull request ([`workflows/release.md`](./workflows/release.md)). Never by hand, with one exception: a line in `CHANGELOG.md`, in the release pull request, for a fix merged from a security advisory. |
| `install_requires` in `setup.py` | The one list of runtime dependencies (`requirements.txt` installs the library from it). A new one needs Antonio's approval: every app that installs the library gets it. |
| `python_requires` and the classifiers in `setup.py` | Which Pythons the library promises to run on. |
| `.github/workflows/publish-to-pypi.yml` | It publishes to PyPI with the `PYPI_API_TOKEN` secret. |
| `.github/workflows/release-please.yml`, `release-please-config.json`, `.github/workflows/pr-title.yml` | They make releases: the release-please app's token tags `v*`, and the config's `changelog-sections` are the allowed title types. |
| `.github/workflows/ci.yml`, `.github/scripts/check-file-length.sh`, `ruff.toml`, `.jscpd.json`, `requirements-dev.txt` | The quality gate: its limits only get stricter ([`pr-and-ci.md`](./pr-and-ci.md)). |
| `.github/workflows/format.yml` | It pushes to pull request branches with the release bot's token. |
| [`.github/rulesets/`](../../.github/rulesets/) | The rules of `main` and of the `v*` tags. GitHub does not read these files: a change is applied with the API (`gh api -X PUT repos/AntonioVentilii/whatsapp-wrapper/rulesets/<id> --input <file>`), only with Antonio's yes, so the file and the live rules stay the same. |
| `LICENSE` | MIT; never change it. |

## What an agent may do without asking

- Change the modules under `whatsapp_wrapper/` and the tests within the scope of the task, with the
  docs that go with it.
- Run the unit tests and build the package locally.

## What an agent must ask about first

- Merging anything: Antonio merges every pull request by hand.
- Pushing a tag or publishing to PyPI: a `v*` tag is a release, and release-please makes it when
  Antonio merges the release pull request.
- A change that breaks the public API (a removed or renamed name, a changed signature or return).
- A new dependency, a new module or package.
- Any call to the real Graph API or Firestore: they need real tokens and act on real chats.

## Security

The repository is public. A security problem (a secret, a way to read or send what one should not)
is never described in a pull request, an issue or a comment: tell Antonio privately. He decides
how it lands (a private advisory, a private fork).

## Meta-update map

Update the page in the same pull request as the change that makes it stale.

| When the change | Update |
| --------------- | ------ |
| adds, moves or splits a module | `structure.md`, the layout in `AGENTS.md` |
| adds a public class, helper, constant or type | `reusability.md` |
| changes how a request is sent, a payload built, an error raised or media stored | `patterns.md` |
| removes an anti-pattern | its line in `patterns.md` |
| adds tests or a test command | `testing.md` |
| changes CI, a local gate or the PR conventions | `pr-and-ci.md` |
| changes the steps of a recurring kind of change | the page under `workflows/` |
| changes what users of the library see | the root `README.md` |
| adds a rule every agent must know before any change | `AGENTS.md` |
