# Patterns

How the code does things today. Follow these; the anti-patterns at the end are in the code but must
not be copied.

## A request to the Graph API

Every call goes through `WhatsAppAPI.request()` ([`core.py:117`](../../whatsapp_wrapper/core.py)),
or its two shortcuts `get_request` and `post_request` ([`core.py:145`](../../whatsapp_wrapper/core.py)).
It checks the method (GET with params, POST with a JSON body), builds the URL from `base_url`
(default `BASE_URL/version`), sends the bearer token, passes `REQUEST_TIMEOUT_SECONDS`, and hands
any answer that is not 200 to the error handler. A message goes to `mobile_url` + `messages`
through `_send_message` ([`core.py:183`](../../whatsapp_wrapper/core.py)).

The one call that does not go through `request()` is the media download, `get_media_data`
([`core.py:156`](../../whatsapp_wrapper/core.py)): it fetches a URL Meta returned, not a Graph path.
It still passes the bearer token and the timeout.

## A message

A `send_*` method builds the payload with `MessageObject`, sends it and returns Graph's answer with
the payload under `data` ([`core.py:204`](../../whatsapp_wrapper/core.py)):

```python
message_obj = MessageObject(to, reply_to_message_id=reply_to_message_id)
payload = message_obj.text(message, preview_url=preview_url)
ret = self._send_message(payload, save_to_db=save_to_db)
```

`MessageObject.base_data` ([`message_object.py:43`](../../whatsapp_wrapper/message_object.py)) is
the part every payload shares (`to`, `messaging_product`, `recipient_type`, the reply `context`);
each builder adds `type` and its own block. Media builders share `_media`
([`message_object.py:104`](../../whatsapp_wrapper/message_object.py)).

## Saving to the database

The database is optional. Without a `DatabaseConfig`, `WhatsAppAPI` warns once at construction and
every save warns and does nothing ([`core.py:176`](../../whatsapp_wrapper/core.py)). With one,
`_send_message` stores each sent message under its Graph id with a timestamp, unless the caller
passes `save_to_db=False`. Collection names are constants at the top of `whatsapp_db.py`
([`whatsapp_db.py:20`](../../whatsapp_wrapper/whatsapp_db.py)).

## Errors and warnings

- A failed Graph call goes to the error handler: the caller's function, called as
  `handler(api, response, data)` through `_custom_error_handler_factory`
  ([`core.py:63`](../../whatsapp_wrapper/core.py)); the default raises
  ([`core.py:33`](../../whatsapp_wrapper/core.py)).
- A wrong argument raises `ValueError` with what was wrong ([`core.py:121`](../../whatsapp_wrapper/core.py)).
- Something the caller should know but that is not an error is a `warnings.warn(..., WhatsAppAPIWarning)`
  ([`core.py:57`](../../whatsapp_wrapper/core.py)).

## Media and audio

`get_media(media_id)` ([`core.py:169`](../../whatsapp_wrapper/core.py)) asks Graph for the URL and
MIME type, refuses a type WhatsApp does not support, downloads, and saves to the cache with a random
name and the type's extension ([`media_utilities.py:52`](../../whatsapp_wrapper/media_utilities.py)).
It returns the file path. ffmpeg runs as a list of arguments, never through a shell, with
`check=True` and a time limit, `AUDIO_CONVERSION_TIMEOUT_SECONDS`
([`audio_utilities.py:24`](../../whatsapp_wrapper/audio_utilities.py)); a run over it is stopped
and raises `subprocess.TimeoutExpired`.

## Style

- Type hints on every public function; `X | None` style unions need `from __future__ import annotations`
  (Python 3.8). Older signatures write `str = None`; new ones write `str | None = None`.
- Docstrings on the public classes: follow the module's own style (`Args:` in `whatsapp_db.py`,
  `Parameters:` in `message_object.py`).
- Strings in single quotes, f-strings for messages.

## Anti-patterns

Found in the code today. Do not copy them; each one is removed in its own pull request, which
deletes its line here.

1. **The bold and italic block is copied** into `send_text`, `send_document`, `send_image` and
   `send_video` ([`core.py:206`](../../whatsapp_wrapper/core.py), 231, 242, 260): one helper should
   do it.
2. **Captions and filenames always go under `image`** in `_media`
   ([`message_object.py:124`](../../whatsapp_wrapper/message_object.py)), whatever the media type:
   a document or a video with a caption fails.
3. **A link is told from an id by `'https' in`** the string
   ([`message_object.py:118`](../../whatsapp_wrapper/message_object.py)), not by its scheme.
4. **`request()` replaces a failed answer with `None`**
   ([`core.py:141`](../../whatsapp_wrapper/core.py)): it keeps the bound error handler's result,
   which is always `None`, so a handler that does not raise hands `None` to callers that call
   `.json()` on it.
5. **A bare `Exception` is raised** by the default error handler and the media download
   ([`core.py:39`](../../whatsapp_wrapper/core.py), [`core.py:159`](../../whatsapp_wrapper/core.py));
   the library has no exception type of its own.
6. **`print()` instead of a warning or a log** ([`media_utilities.py:36`](../../whatsapp_wrapper/media_utilities.py),
   49, [`whatsapp_db.py:120`](../../whatsapp_wrapper/whatsapp_db.py)).
7. **Two cache cleanups can cross**: `delete_old_files_in_cache`
   ([`media_utilities.py:32`](../../whatsapp_wrapper/media_utilities.py)) runs on every save, and two
   saves at once can both try to stat or delete the same old file; the loser raises and its
   download fails.
8. **A failed ffmpeg run leaves its partial output file**
   ([`audio_utilities.py:24`](../../whatsapp_wrapper/audio_utilities.py)).
9. **`get_banned_user` returns `['access_token']`** of the document
   ([`whatsapp_db.py:298`](../../whatsapp_wrapper/whatsapp_db.py)), a field banned users do not have.
10. **`find_message_chain` checks `message_id is None`** where it means the next id
    ([`whatsapp_db.py:94`](../../whatsapp_wrapper/whatsapp_db.py)): the check can never fire.
11. **Commented-out code and TODOs** ([`whatsapp_db.py:339`](../../whatsapp_wrapper/whatsapp_db.py),
    341, [`message_object.py:222`](../../whatsapp_wrapper/message_object.py)), and three stub builders
    that only raise `NotImplementedError` ([`message_object.py:221`](../../whatsapp_wrapper/message_object.py)).
12. **`get_filtered_chat` is one deep loop** of type juggling and six operator branches
    ([`whatsapp_db.py:217`](../../whatsapp_wrapper/whatsapp_db.py)).
13. **The banned list is read from the database on every access**, and `ban_users` reads it once per
    user ([`core.py:84`](../../whatsapp_wrapper/core.py), 93).
14. **Importing `configs` creates the cache folder** ([`configs.py:16`](../../whatsapp_wrapper/configs.py)),
    a side effect at import time.
15. **The runtime dependencies are written twice**, in `install_requires` and `requirements.txt`,
    and `requirements.txt` mixes in the build tools (`wheel`, `twine`).
16. **Boolean flag parameters** switch what a function does (`bold`, `italic`, `save_to_db`,
    `each_line`, `raise_error`, `chain_mode`, ...). They are public API and stay; do not add new ones
    (rule 9 of the standard).
17. **f-strings with nothing to fill** ([`core.py:124`](../../whatsapp_wrapper/core.py), 127, 129).
18. **The README's install line names another package** (`pip install whatsappapi`,
    [`README.md:30`](../../README.md)).
