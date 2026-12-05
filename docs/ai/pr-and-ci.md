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

One workflow, [`publish-to-pypi.yml`](../../.github/workflows/publish-to-pypi.yml): on a `v*` tag it
builds the package with Python 3.11 and uploads it to PyPI. Nothing runs on a pull request yet.

## Before opening a pull request

1. `python -m unittest discover -s tests -t .`
2. `python -c "import whatsapp_wrapper"`
3. `python setup.py sdist bdist_wheel` when `setup.py` changed.
4. The docs pages the change makes stale ([`governance.md`](./governance.md#meta-update-map)).

## Merging

Antonio merges every pull request by hand: never merge, never turn on auto-merge. A merge does not
publish: only a `v*` tag does.
