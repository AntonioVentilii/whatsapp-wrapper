# Pull requests and CI

One purpose per pull request, whatever its size, and pull requests that start in parallel from
`main` rather than stacked: rules 2 (scoped) and 3 (parallel, not stacked) of the
[standard](https://github.com/AntonioVentilii/officina/blob/main/standards/code.md).

## Title

Conventional Commits, as in the first commits of the history: `type(scope): imperative sentence`,
with `type` one of `feat`, `fix`, `refactor`, `docs`, `test`, `ci`, `chore`, and the module as the
optional scope:

- `fix(media): ...`
- `refactor(core): ...`
- `docs(ai): ...`

A release is `chore(release): x.y.z` ([`workflows/release.md`](./workflows/release.md)). A title
that needs "and" between two things is two pull requests.

## Body

Plain prose or short bullets: why (what was broken or missing, with the evidence), what changes, how
it was tested, and what a user of the library has to change, if anything. No AI attribution lines;
no line starts with `Test:` or `Fix:`.

## CI

Two workflows:

- [`ci.yml`](../../.github/workflows/ci.yml), on every pull request and on pushes to `main`: the
  `quality-gate` job below. Its token can only read the repository.
- [`publish-to-pypi.yml`](../../.github/workflows/publish-to-pypi.yml): on a `v*` tag it builds the
  package with Python 3.11 and uploads it to PyPI.

## The quality gate

Set at today's code; it only gets stricter.

- **ruff** ([`ruff.toml`](../../ruff.toml), version pinned in
  [`requirements-dev.txt`](../../requirements-dev.txt)): pyflakes and pycodestyle, lines of 120,
  and for every function: complexity, branches, returns, statements, arguments, nesting depth, no
  boolean flag parameters, no commented-out code. The limits are in `ruff.toml`.
- **jscpd** ([`.jscpd.json`](../../.jscpd.json)): no more duplicated Python than today (threshold
  1.62%, the `send_*` methods' bold and italic block).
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
3. The gate: `pip install -r requirements-dev.txt && ruff check .`, then `npx jscpd@5.4.2 .`, then
   `bash .github/scripts/check-file-length.sh`.
4. `python setup.py sdist bdist_wheel` when `setup.py` changed.
5. The docs pages the change makes stale ([`governance.md`](./governance.md#meta-update-map)).

## Merging

Antonio merges every pull request by hand: never merge, never turn on auto-merge. A merge does not
publish: only a `v*` tag does.
