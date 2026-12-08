# Structure

One package, [`whatsapp_wrapper/`](../../whatsapp_wrapper/), flat: one module per concern.
[`__init__.py`](../../whatsapp_wrapper/__init__.py) exports only `WhatsAppAPI`; everything else is
imported from its module (`from whatsapp_wrapper.audio_utilities import convert_audio_to_mp3`).

| Module | Owns | Imports from the package |
| ------ | ---- | ------------------------ |
| `configs.py` | Graph API base URL and version, the request and conversion timeouts, the cache folder | nothing |
| `exceptions.py` | The library's warning and exception types, and `warn_the_caller` that raises the warning | nothing |
| `message_object.py` | The JSON payload of every message type | `configs` |
| `media_utilities.py` | Which MIME types WhatsApp accepts, saving media to the cache, cleaning it | `configs` |
| `audio_utilities.py` | Finding ffmpeg, converting audio between formats | `configs` |
| `chat.py` | Reading a chat's messages: its text messages, a reply chain, the filter comparisons | nothing |
| `whatsapp_db.py` | `DatabaseConfig`, `WhatsAppDB` on Firestore | `chat`, `configs`, `exceptions` |
| `text_markup.py` | WhatsApp's text markup: `*bold*`, `_italic_`, any marker around each line | nothing |
| `senders.py` | `MessageSenders`: the `send_*` methods, which `WhatsAppAPI` inherits; `OptionalText` | `message_object`, `text_markup` |
| `core.py` | `WhatsAppAPI`: HTTP to the Graph API, media, bans, saving sent messages; re-exports `MessageObject` and the text markup helpers | `configs`, `exceptions`, `media_utilities`, `message_object`, `senders`, `text_markup`, `whatsapp_db` |

## Direction of imports

`core.py` sits on top and may import every other module; the others never import `core.py`.
`configs.py`, `exceptions.py`, `text_markup.py` and `chat.py` import nothing from the package, and
`message_object.py` only `configs.py`, so anything can use them. `core.py` does not use `audio_utilities.py`: apps call it directly.
Use relative imports inside the package (`from . import configs`, `from .configs import BASE_URL`).

## Where new code goes

- A new message type: a builder in `message_object.py`, a `send_*` method in `senders.py`
  ([`workflows/add-message-type.md`](./workflows/add-message-type.md)).
- A new Graph API call: a method on `WhatsAppAPI` that goes through `request()`.
- A constant about the Graph API or the cache: `configs.py`.
- A new exception or warning type: `exceptions.py`.
- Media handling that is not audio: `media_utilities.py`; audio: `audio_utilities.py`.
- Anything about Firestore: `whatsapp_db.py`; logic on a chat's messages that needs no database: `chat.py`.
- Tests: `tests/test_<topic>.py`.

A new module or package is a question for Antonio first.
