# AGENTS.md

The entry point for every coding agent working in this repository (Claude Code, Cursor, Codex,
Copilot and the rest). It is short on purpose: the detail lives under [`docs/ai/`](./docs/ai/).

## What this repository is

`whatsapp_wrapper` is a small Python library, published on PyPI under that name
([`setup.py`](./setup.py)), that wraps Meta's WhatsApp Cloud API: one class, `WhatsAppAPI`
([`whatsapp_wrapper/core.py`](./whatsapp_wrapper/core.py)), sends texts, reactions, media, interactive
messages, contact cards and templates ([`whatsapp_wrapper/senders.py`](./whatsapp_wrapper/senders.py)),
marks messages as read and downloads media; an optional Firestore database
([`whatsapp_wrapper/whatsapp_db.py`](./whatsapp_wrapper/whatsapp_db.py), on top of `firestore-wrapper`)
keeps chats and banned users; ffmpeg converts audio
([`whatsapp_wrapper/audio_utilities.py`](./whatsapp_wrapper/audio_utilities.py)).

Things that are not obvious from the code:

- **Other projects install it from PyPI.** CHaDitt (`AntonioVentilii/CHaDitt`) pins a version and
  calls `WhatsAppAPI.get_media`, `send_text`, `send_reaction`, `mark_as_read`, `post_request` and
  `mobile_url`, `MessageObject`, `get_ffmpeg_path` and `convert_audio_to_mp3`. A change to a public
  name or signature breaks them: keep the old one working, or say so in the pull request.
- **A `v*` tag is a release.** [`publish-to-pypi.yml`](./.github/workflows/publish-to-pypi.yml)
  builds and uploads to PyPI the commit a `v*` tag points to. release-please keeps a
  `chore(release): vX.Y.Z` pull request open with the version in [`setup.py`](./setup.py) and the
  changelog; when Antonio merges it, it tags the release. Pull request titles are conventional
  commits, since they become the changelog.
- **Every Graph API call, media download and ffmpeg run has a time limit**, `REQUEST_TIMEOUT_SECONDS`
  and `AUDIO_CONVERSION_TIMEOUT_SECONDS` ([`configs.py`](./whatsapp_wrapper/configs.py)). A new call
  passes the one that fits. Firestore calls in `WhatsAppDB` go through `firestore-wrapper` and have no
  timeout of ours.
- **The error handler decides what a failed call does.** `request()` hands every non-200 answer to
  `error_handler(api, response, data)` ([`core.py:122`](./whatsapp_wrapper/core.py)); the default
  raises. When the handler does not raise, `request()` returns Meta's answer as it came.
- **Downloaded media lands in a cache folder** under the system temp dir, `cache_dir()`
  ([`configs.py:46`](./whatsapp_wrapper/configs.py)), made at first use, not on import; each save
  deletes the files older than a week ([`media_utilities.py:45`](./whatsapp_wrapper/media_utilities.py)).
  Callers delete what they are done with.
- **Python 3.8 and later** (`python_requires` in `setup.py`): modules that use `X | Y` or `list[str]`
  in annotations start with `from __future__ import annotations`.

## Commands

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt                    # the library, editable, with its deps; wheel, twine
python -m unittest discover -s tests -t .          # the unit tests, all mocked, no network
python -c "import whatsapp_wrapper"                # the package imports
python setup.py sdist bdist_wheel                  # what the publish workflow builds
pip install -r requirements-dev.txt && ruff check . && ruff format --check . && npx --yes jscpd@5.4.2 . \
  && bash .github/scripts/check-file-length.sh    # the quality gate
```

Audio conversion needs ffmpeg, on `PATH` or installed with `ffdl install` (from `ffmpeg-downloader`).

## Layout

| Path | What it holds |
| ---- | ------------- |
| [`whatsapp_wrapper/core.py`](./whatsapp_wrapper/core.py) | `WhatsAppAPI`: requests, media, bans; re-exports `wrap_text`, `to_bold`, `to_italic` |
| [`whatsapp_wrapper/senders.py`](./whatsapp_wrapper/senders.py) | `MessageSenders`: the `send_*` methods `WhatsAppAPI` inherits |
| [`whatsapp_wrapper/text_markup.py`](./whatsapp_wrapper/text_markup.py) | `wrap_text`, `to_bold`, `to_italic`: WhatsApp's text markup |
| [`whatsapp_wrapper/message_object.py`](./whatsapp_wrapper/message_object.py) | `MessageObject`: the JSON payload of each message type |
| [`whatsapp_wrapper/media_utilities.py`](./whatsapp_wrapper/media_utilities.py) | Supported MIME types, the media cache |
| [`whatsapp_wrapper/audio_utilities.py`](./whatsapp_wrapper/audio_utilities.py) | Finding ffmpeg, converting audio |
| [`whatsapp_wrapper/whatsapp_db.py`](./whatsapp_wrapper/whatsapp_db.py) | `WhatsAppDB` on Firestore: chats, banned users, conversations |
| [`whatsapp_wrapper/chat.py`](./whatsapp_wrapper/chat.py) | A chat's messages without the database: text messages, reply chains, filters |
| [`whatsapp_wrapper/configs.py`](./whatsapp_wrapper/configs.py) | Graph API URL and version, the timeouts, the cache folder |
| [`whatsapp_wrapper/exceptions.py`](./whatsapp_wrapper/exceptions.py) | `WhatsAppAPIWarning`, `WhatsAppAPIError`, `warn_the_caller` |
| [`tests/`](./tests/) | Unit tests, `unittest`, network mocked |
| [`.github/workflows/ci.yml`](./.github/workflows/ci.yml) | The quality gate on every pull request |
| [`.github/workflows/format.yml`](./.github/workflows/format.yml) | Sorts the imports and runs `ruff format` on every pull request, committed to its branch |
| [`.github/scripts/check-file-length.sh`](./.github/scripts/check-file-length.sh) | The file-length check and its per-file caps |
| [`.github/workflows/publish-to-pypi.yml`](./.github/workflows/publish-to-pypi.yml) | Build and upload to PyPI on a `v*` tag |
| [`.github/workflows/release-please.yml`](./.github/workflows/release-please.yml), [`release-please-config.json`](./release-please-config.json) | The release pull request, the tag and the changelog |
| [`.github/workflows/pr-title.yml`](./.github/workflows/pr-title.yml) | A pull request title must be a conventional commit |

More in [`docs/ai/structure.md`](./docs/ai/structure.md).

## The standard

Every change follows the code standard:
[`docs/ai/code-standard.md`](./docs/ai/code-standard.md). Cite its rules by number and name ("rule 5, one value, one place"). This repository adds only:

- **Graph API facts live in [`configs.py`](./whatsapp_wrapper/configs.py)**: the base URL, the
  version, the messaging product, the timeout. Never a bare `graph.facebook.com`, `v19.0`,
  `'whatsapp'` or `30` elsewhere.
- **A payload is built by `MessageObject`**, a request is sent by `WhatsAppAPI`: a new message type
  gets a builder in `message_object.py` and a `send_*` method in `senders.py` that calls it.
- **The public API only grows.** A rename or a changed signature keeps the old name working, since
  apps on PyPI call it.
- **The repository is public.** A security problem goes to Antonio privately, never into a pull
  request, issue or comment ([`docs/ai/governance.md`](./docs/ai/governance.md)).

## Before you change something, read

| You are about to | Read first |
| ---------------- | ---------- |
| change anything | [`docs/ai/governance.md`](./docs/ai/governance.md) |
| add a module or move code | [`docs/ai/structure.md`](./docs/ai/structure.md) |
| write a helper, a constant or a type | [`docs/ai/reusability.md`](./docs/ai/reusability.md) |
| send a request, build a payload, handle an error | [`docs/ai/patterns.md`](./docs/ai/patterns.md) |
| add a message type or a `send_*` method | [`docs/ai/workflows/add-message-type.md`](./docs/ai/workflows/add-message-type.md) |
| release a new version to PyPI | [`docs/ai/workflows/release.md`](./docs/ai/workflows/release.md) |
| test or verify a change | [`docs/ai/testing.md`](./docs/ai/testing.md) |
| open a pull request | [`docs/ai/pr-and-ci.md`](./docs/ai/pr-and-ci.md) |

## Truth hierarchy

Highest wins: the code on `main`, then CI, then `CODEOWNERS` (none yet), then `docs/ai/**`, then this
file, then tool layers ([`CLAUDE.md`](./CLAUDE.md) and the like). On a contradiction, stop and ask.

## Keep these docs true

A pull request that adds a pattern, a shared helper, a convention or a workflow updates the matching
page in the same pull request; [`docs/ai/governance.md`](./docs/ai/governance.md#meta-update-map)
says which page covers which change. Docs that no longer match the code are a bug.
