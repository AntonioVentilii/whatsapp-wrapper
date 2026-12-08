# Patterns

How the code does things today. Follow these; the anti-patterns at the end are in the code but must
not be copied.

## A request to the Graph API

Every call goes through `WhatsAppAPI.request()` ([`core.py:93`](../../whatsapp_wrapper/core.py)),
or its two shortcuts `get_request` and `post_request` ([`core.py:126`](../../whatsapp_wrapper/core.py)).
It checks the method (GET with params, POST with a JSON body), builds the URL from `base_url`
(default `BASE_URL/version`), sends the bearer token, passes `REQUEST_TIMEOUT_SECONDS`, and hands
any answer that is not 200 to the error handler. A message goes to `mobile_url` + `messages`
through `_send_message` ([`core.py:160`](../../whatsapp_wrapper/core.py)).

The one call that does not go through `request()` is the media download, `get_media_data`
([`core.py:139`](../../whatsapp_wrapper/core.py)): it fetches a URL Meta returned, not a Graph path.
It still passes the bearer token and the timeout.

## A message

A `send_*` method builds the payload with `MessageObject`, sends it and returns Graph's answer with
the payload under `data` ([`senders.py:43`](../../whatsapp_wrapper/senders.py)). The `send_*` methods live in
`MessageSenders` (`senders.py`), which `WhatsAppAPI` inherits; `_send_message` stays on the client:

```python
message_obj = MessageObject(to, reply_to_message_id=reply_to_message_id)
payload = message_obj.text(message, preview_url=preview_url)
return self._send_message(payload, save_to_db=save_to_db)
```

`MessageObject.base_data` ([`message_object.py:62`](../../whatsapp_wrapper/message_object.py)) is
the part every payload shares (`to`, `messaging_product`, `recipient_type`, the reply `context`);
each builder hands it, its type and its block to `_typed`, which writes the block under the key named
after the type. A reaction starts from `_recipient`, the same without the
`context`, since its own block names the message it reacts to. Media builders share `media`
([`message_object.py:104`](../../whatsapp_wrapper/message_object.py)), and the media senders
`_send_media`, which builds a media payload with it and sends it.

## Saving to the database

The database is optional. Without a `DatabaseConfig`, `WhatsAppAPI` warns once at construction and
every save warns, without the message, and does nothing ([`core.py:153`](../../whatsapp_wrapper/core.py)). With one,
`_send_message` stores each sent message under its Graph id with a timestamp, unless the caller
passes `save_to_db=False`. Collection names are constants at the top of `whatsapp_db.py`
([`whatsapp_db.py:27`](../../whatsapp_wrapper/whatsapp_db.py)).

`banned_users` reads the database on every access, on purpose ([`core.py:66`](../../whatsapp_wrapper/core.py)): a
ban stored by another process or instance of the app counts at once. Do not cache it.

## Errors and warnings

- A failed Graph call goes to the error handler: the caller's function, called as
  `handler(api, response, data)` bound to the client with `functools.partial`
  ([`core.py:55`](../../whatsapp_wrapper/core.py)); the default raises `WhatsAppAPIError`
  ([`core.py:26`](../../whatsapp_wrapper/core.py)), as does a failed media download.
- A failure of the library's own is a `WhatsAppAPIError` ([`exceptions.py`](../../whatsapp_wrapper/exceptions.py)),
  never a bare `Exception`; a new kind of failure subclasses it.
- A wrong argument raises `ValueError` with what was wrong ([`core.py:104`](../../whatsapp_wrapper/core.py)).
- Something the caller should know but that is not an error is a `WhatsAppAPIWarning`, raised with
  `warn_the_caller(message)` ([`exceptions.py:17`](../../whatsapp_wrapper/exceptions.py)): it points at the
  first line outside the package that led to it (the app's `send_text` or `WhatsAppAPI(...)`), however
  deep the library's own calls go. Never a bare `warnings.warn` in the package.
- What the library does on its own, such as the cache cleanup, goes to its module's
  `logger = logging.getLogger(__name__)` ([`media_utilities.py:13`](../../whatsapp_wrapper/media_utilities.py)),
  at `debug` for routine and `warning` for the unexpected. The app chooses what to show; new code never
  prints.

## Media and audio

`get_media(media_id)` ([`core.py:149`](../../whatsapp_wrapper/core.py)) asks Graph for the URL and
MIME type, refuses a type WhatsApp does not support, downloads, and saves to the cache with a random
name and the type's extension ([`media_utilities.py:61`](../../whatsapp_wrapper/media_utilities.py)).
It returns the file path. ffmpeg runs as a list of arguments, never through a shell, with
`check=True` and a time limit, `AUDIO_CONVERSION_TIMEOUT_SECONDS`
([`audio_utilities.py:32`](../../whatsapp_wrapper/audio_utilities.py)); a run over it is stopped
and raises `subprocess.TimeoutExpired`. A run that fails or is stopped deletes what it wrote before
the error goes up.

## Style

- Type hints on every public function; `X | None` style unions need `from __future__ import annotations`
  (Python 3.8). Older signatures write `str = None`; new ones write `str | None = None`.
- Docstrings on the public classes: follow the module's own style (`Args:` in `whatsapp_db.py`,
  `Parameters:` in `message_object.py`).
- Strings in single quotes (ruff checks it), f-strings for messages.
- Straight code: rule 16 of the standard.

## Anti-patterns

Found in the code today. Do not copy them; each one is removed in its own pull request, which
deletes its line here.

16. **Boolean flag parameters** switch what a function does (`bold`, `italic`, `save_to_db`,
    `each_line`, `raise_error`, `chain_mode`, ...). They are public API and stay; do not add new ones
    (rule 9 of the standard). One exception, Antonio's choice: a new `send_*` method takes
    `*, save_to_db: bool = True`, keyword-only, so it matches its neighbours
    ([`workflows/add-message-type.md`](./workflows/add-message-type.md)).
