# Pull requests and CI

One purpose per pull request, whatever its size, and pull requests that start in parallel from
`main` rather than stacked: rules 2 (scoped) and 3 (parallel, not stacked) of the
[standard](./code-standard.md).

## Title

Conventional Commits: `type(scope): imperative sentence`, with `type` one of the
`changelog-sections` in [`release-please-config.json`](../../release-please-config.json) and the
module as the optional scope. The squash merge makes the title the commit on `main` and
release-please builds the changelog from it, so [`pr-title.yml`](../../.github/workflows/pr-title.yml)
fails a pull request whose title is not one:

- `fix(media): ...`
- `refactor(core): ...`
- `docs(ai): ...`

A release is release-please's `chore(release): vX.Y.Z` ([`workflows/release.md`](./workflows/release.md)). A title
that needs "and" between two things is two pull requests.

## Body

Plain prose or short bullets: why (what was broken or missing, with the evidence), what changes, how
it was tested, and what a user of the library has to change, if anything. No AI attribution lines;
no line starts with `Test:` or `Fix:`.

## CI

Five workflows:

- [`ci.yml`](../../.github/workflows/ci.yml), on every pull request and on pushes to `main`: the
  `quality-gate` job below, and `unit-tests`, the tests on the oldest and the newest Python the
  library supports ([`testing.md`](./testing.md)). Its token can only read the repository.
- [`pr-title.yml`](../../.github/workflows/pr-title.yml), on every pull request: the job
  "Conventional PR title" above.
- [`format.yml`](../../.github/workflows/format.yml), on every pull request: sorts the imports
  (`ruff check --select I --fix .`), runs `ruff format .` and, on a branch of this repository, commits
  what they changed to the branch with the release bot's token, so CI runs again on the formatted
  commit. The token lives only in a second job that runs nothing from the pull request: it applies the
  first job's patch, commits and pushes. On a pull request from a fork it only fails when the code is
  not formatted.
- [`release-please.yml`](../../.github/workflows/release-please.yml), on every push to `main`: opens
  or updates the release pull request, and tags `vX.Y.Z` when it merges.
- [`publish-to-pypi.yml`](../../.github/workflows/publish-to-pypi.yml): on a `v*` tag it builds the
  package with Python 3.11 and uploads it to PyPI.

`quality-gate`, "Conventional PR title", `unit-tests (3.8)` and `unit-tests (3.14)` are the required
checks of `main` ([`main.json`](../../.github/rulesets/main.json)): a pull request merges only when all
of them pass.

## The quality gate

Set at today's code; it only gets stricter.

- **ruff** ([`ruff.toml`](../../ruff.toml), version pinned in
  [`requirements-dev.txt`](../../requirements-dev.txt)): pyflakes and pycodestyle, lines of 120,
  and for every function: complexity, branches, returns, statements, arguments, nesting depth, no
  boolean flag parameters, no commented-out code; strings in single quotes; imports sorted and grouped
  as isort does (`ruff check --select I --fix .` sorts them); straight code (RET, C4, PIE, PERF, RSE:
  no `else` after a `return`, no needless `list()` or `dict()`, no useless `pass`, no slow loops, no
  `raise Error()` for `raise Error`), the simpler form (SIM: one `with` for several contexts, a file
  opened in a `with`), the newer syntax Python 3.8 allows (UP: `X | None` in annotations) and PEP 8
  names (N); no bare number in a comparison (PLR2004: `HTTPStatus.OK`, not `200`);
  likely bugs (B: a warning sets its `stacklevel`, as `warn_the_caller` does); a parameter that
  defaults to `None` typed `X | None` (RUF013). The limits are in `ruff.toml`.
- **ruff format**: the layout (line breaks, indents, blank lines, trailing commas) is the formatter's,
  set in `ruff.toml` under `[format]`. `ruff format .` writes it, `format.yml` commits it to a pull
  request's branch, and CI runs `ruff format --check .`. When it breaks a long signature one parameter
  per line, a baseline `noqa` goes on the line ruff reports.
- **jscpd** ([`.jscpd.json`](../../.jscpd.json)): no duplicated Python (threshold 0%).
- **File length**: 300 lines per Python file; a file over it today has its own cap, its length today, in
  [`check-file-length.sh`](../../.github/scripts/check-file-length.sh).

A `noqa` on a line is that line's baseline: the code that was over a limit when the gate came in.
The boolean flags of the public API keep theirs (apps call them); every other one goes in the pull
request that fixes it, and ruff's RUF100 fails on a `noqa` no longer needed. When a pull request
brings a number down (a file's length, the duplication), it lowers the cap to match in the same pull
request, and drops a file's own cap once the file is under 300. Never add a `noqa`, raise a limit or
loosen a threshold to get to green (rule 11 of the standard): change the code.

## Before opening a pull request

1. `python -m unittest discover -s tests -t .`
2. `python -c "import whatsapp_wrapper"`
3. The gate: `pip install -r requirements-dev.txt && ruff check . && ruff format --check .`, then
   `npx jscpd@5.4.2 .`, then `bash .github/scripts/check-file-length.sh`.
4. `python setup.py sdist bdist_wheel` when `setup.py` changed.
5. The docs pages the change makes stale ([`governance.md`](./governance.md#meta-update-map)).

## Merging

Antonio merges every pull request by hand: never merge, never turn on auto-merge. A merge does not
publish: only a `v*` tag does, and release-please makes one only when Antonio merges its release pull
request.
