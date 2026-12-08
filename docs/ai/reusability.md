# Reusability catalog

What already exists. Search here and in the code before writing something new (rule 4 of the
standard); add a line here when you add something others could use.

## Constants: `configs.py`

| Name | Line | What |
| ---- | ---- | ---- |
| `BASE_URL` | [`configs.py:7`](../../whatsapp_wrapper/configs.py) | `https://graph.facebook.com` |
| `LAST_API_VERSION` | [`configs.py:9`](../../whatsapp_wrapper/configs.py) | The Graph API version used unless the caller passes one |
| `MESSAGING_PRODUCT` | [`configs.py:12`](../../whatsapp_wrapper/configs.py) | The product every message call names |
| `REQUEST_TIMEOUT_SECONDS` | [`configs.py:16`](../../whatsapp_wrapper/configs.py) | Timeout of every Graph call and media download |
| `AUDIO_CONVERSION_TIMEOUT_SECONDS` | [`configs.py:21`](../../whatsapp_wrapper/configs.py) | Time limit of one ffmpeg conversion |
| `cache_dir()`, `CACHE_DIR` | [`configs.py:46`](../../whatsapp_wrapper/configs.py) | Where downloaded media and decoded credentials are written, made at first use; inside the package call `cache_dir()` |
| `open_private_for_writing(path)` | [`configs.py:63`](../../whatsapp_wrapper/configs.py) | Opens a file for writing that only this user can read (0600, never through a link) |

## Sending: `core.py` and `senders.py`

| Name | Line | What |
| ---- | ---- | ---- |
| `wrap_text(text, wrap, each_line=True)` | [`text_markup.py:1`](../../whatsapp_wrapper/text_markup.py) | Wraps each line of a text in a marker; with `each_line=False`, the whole text once |
| `to_bold`, `to_italic` | [`text_markup.py:7`](../../whatsapp_wrapper/text_markup.py) | WhatsApp's `*bold*` and `_italic_`, line by line |
| `_format_text(text, *, bold, italic)` | [`senders.py:13`](../../whatsapp_wrapper/senders.py) | The `send_*` methods' `bold` and `italic`, private: bold first, then italic; a `None` caption stays `None` whatever the flags |
| `OptionalText` | [`senders.py:10`](../../whatsapp_wrapper/senders.py) | The type of a text parameter a caller may leave out (`Optional[str]`), in the `send_*` signatures |
| `WhatsAppAPI` | [`core.py:32`](../../whatsapp_wrapper/core.py) | The client: `mobile_id`, token, Graph version, optional database and error handler |
| `.request`, `.get_request`, `.post_request` | [`core.py:93`](../../whatsapp_wrapper/core.py) | Any Graph call, with token, timeout and error handler |
| `.base_url`, `.mobile_url`, `.headers` | [`core.py:82`](../../whatsapp_wrapper/core.py) | The Graph URL with version, the phone number's URL, the bearer header |
| `.get_media`, `.get_media_details`, `.get_media_data`, `.get_media_file` | [`core.py:136`](../../whatsapp_wrapper/core.py) | Media by id: metadata, bytes, a file in the cache |
| `.mark_as_read` | [`core.py:169`](../../whatsapp_wrapper/core.py) | Blue ticks on a received message |
| `.send_text`, `.send_reaction`, `.send_audio`, `.send_document`, `.send_image`, `.send_sticker`, `.send_video`, `.send_interactive`, `.send_contacts`, `.send_template` | [`senders.py:43`](../../whatsapp_wrapper/senders.py) | One per message type; each returns Graph's answer with the payload under `data` |
| `.save_message_to_db` | [`core.py:153`](../../whatsapp_wrapper/core.py) | Stores a message, or warns without a database |
| `.ban_users`, `.banned_users`, `.get_db_banned_users` | [`core.py:62`](../../whatsapp_wrapper/core.py) | Banned users, in memory or in the database |

## Payloads: `message_object.py`

| Name | Line | What |
| ---- | ---- | ---- |
| `MessageObject(to, reply_to_message_id)` | [`message_object.py:6`](../../whatsapp_wrapper/message_object.py) | The payload builder |
| `.base_data` | [`message_object.py:62`](../../whatsapp_wrapper/message_object.py) | Fields every payload shares, with the reply context |
| `.media(media_type, media_id_or_url, caption, filename)` | [`message_object.py:104`](../../whatsapp_wrapper/message_object.py) | Any media payload, by its type; `audio`, `document`, `image`, `sticker` and `video` call it |
| `.text`, `.reaction`, `.audio`, `.document`, `.image`, `.sticker`, `.video`, `.location`, `.contacts`, `.interactive`, `.template` | [`message_object.py:74`](../../whatsapp_wrapper/message_object.py) | One builder per message type |

## Media and audio

| Name | Line | What |
| ---- | ---- | ---- |
| `supported_types`, `flat_supported_types` | [`media_utilities.py:15`](../../whatsapp_wrapper/media_utilities.py) | MIME types WhatsApp accepts, by media kind and flat |
| `type_to_extension` | [`media_utilities.py:33`](../../whatsapp_wrapper/media_utilities.py) | Extensions `mimetypes` gets wrong (`audio/ogg` is `.ogg`) |
| `check_media_type_supported` | [`media_utilities.py:38`](../../whatsapp_wrapper/media_utilities.py) | Is a MIME type supported (or raise) |
| `delete_old_files_in_cache` | [`media_utilities.py:45`](../../whatsapp_wrapper/media_utilities.py) | Deletes cache files older than a week |
| `save_media_to_temp_cache` | [`media_utilities.py:61`](../../whatsapp_wrapper/media_utilities.py) | Writes bytes to a new file in the cache, returns its path |
| `get_ffmpeg_path` | [`audio_utilities.py:12`](../../whatsapp_wrapper/audio_utilities.py) | ffmpeg on `PATH`, else the one `ffdl install` put down |
| `convert_audio(input, output)` | [`audio_utilities.py:20`](../../whatsapp_wrapper/audio_utilities.py) | Any audio to the format of the output's extension |
| `convert_audio_to_mp3`, `convert_ogg_to_mp3` | [`audio_utilities.py:43`](../../whatsapp_wrapper/audio_utilities.py) | To mp3 next to the input; the second is an old name kept for callers |

## Chats: `chat.py`

Pure functions on a chat's messages (a dict of message id to message), no Firestore. `whatsapp_db.py`
imports them, and they are still importable from there for apps that did before.

| Name | Line | What |
| ---- | ---- | ---- |
| `clean_chat_data`, `find_message_chain` | [`chat.py:15`](../../whatsapp_wrapper/chat.py) | A chat's text messages; the reply chain that ends at a message |
| `COMPARISONS`, `message_matches` | [`chat.py:51`](../../whatsapp_wrapper/chat.py) | The operators a chat filter takes; whether a message matches one filter (numbers compared as floats) |

## Database: `whatsapp_db.py`

| Name | Line | What |
| ---- | ---- | ---- |
| `DatabaseConfig` | [`whatsapp_db.py:20`](../../whatsapp_wrapper/whatsapp_db.py) | Credentials (path or base64 JSON), database name, backup folder |
| `CHAT_COLLECTION`, `BANNED_USERS_COLLECTION`, `COLLECTIONS` | [`whatsapp_db.py:27`](../../whatsapp_wrapper/whatsapp_db.py) | Firestore collection names |
| `encoded_credentials_to_json`, `json_to_encoded_credentials` | [`whatsapp_db.py:35`](../../whatsapp_wrapper/whatsapp_db.py) | Base64 credentials to a file and back |
| `configure_database` | [`whatsapp_db.py:50`](../../whatsapp_wrapper/whatsapp_db.py) | `DatabaseConfig` to a `WhatsAppDB` |
| `WhatsAppDB` | [`whatsapp_db.py:75`](../../whatsapp_wrapper/whatsapp_db.py) | Chats and banned users on `firestore_wrapper.FirestoreDB`; `get_conversation` reads a history or a chain |

## Types

| Name | Line | What |
| ---- | ---- | ---- |
| `WhatsAppAPIWarning` | [`exceptions.py:6`](../../whatsapp_wrapper/exceptions.py) | Every warning the library emits |
| `warn_the_caller(message)` | [`exceptions.py:17`](../../whatsapp_wrapper/exceptions.py) | A `WhatsAppAPIWarning` at the app's line that led to it, not the library's |
| `WhatsAppAPIError` | [`exceptions.py:10`](../../whatsapp_wrapper/exceptions.py) | A failed Graph call (default error handler) or media download |
