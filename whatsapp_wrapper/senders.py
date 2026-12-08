from __future__ import annotations

from typing import Optional

from .message_object import MessageObject
from .text_markup import to_bold, to_italic

# Text a caller may leave out (a caption, a reply's message id): one name for it keeps the send_* signatures short.
# Optional, not `str | None`: an alias is evaluated at import, and Python 3.8 has no `|` between types.
OptionalText = Optional[str]


def _format_text(text: OptionalText, *, bold: bool, italic: bool) -> OptionalText:
    # The send_* methods' own bold and italic flags, as markers in one place: bold first, so both give _*text*_;
    # a media sent without a caption has none. Private: the flags stay the public send_* methods' own.
    if text is None:
        return None
    if bold:
        text = to_bold(text)
    if italic:
        text = to_italic(text)
    return text


class MessageSenders:
    """The `send_*` methods of `WhatsAppAPI`, which inherits them: each builds a payload with `MessageObject` and
    sends it with the client's `_send_message`."""

    def _send_media(
        self,
        media_type: str,
        to: str,
        media_id_or_url: str,
        reply_to_message_id: OptionalText,
        *,
        save_to_db: bool,
        **block,
    ) -> dict:
        # The media senders differ only in their type and their block's fields: one body builds and sends them all.
        message = MessageObject(to, reply_to_message_id=reply_to_message_id)
        return self._send_message(message.media(media_type, media_id_or_url, **block), save_to_db=save_to_db)

    def send_text(  # noqa: PLR0913
        self,
        to: str,
        message: str,
        preview_url: bool = False,  # noqa: FBT001, FBT002
        reply_to_message_id: OptionalText = None,
        save_to_db: bool = True,  # noqa: FBT001, FBT002
        bold: bool = False,  # noqa: FBT001, FBT002
        italic: bool = False,  # noqa: FBT001, FBT002
    ) -> dict:
        message = _format_text(message, bold=bold, italic=italic)
        message_obj = MessageObject(to, reply_to_message_id=reply_to_message_id)
        payload = message_obj.text(message, preview_url=preview_url)
        return self._send_message(payload, save_to_db=save_to_db)

    def send_reaction(self, to: str, reply_to_message_id: str, emoji: str, save_to_db: bool = True) -> dict:  # noqa: FBT001, FBT002
        message_obj = MessageObject(to, reply_to_message_id=reply_to_message_id)
        payload = message_obj.reaction(emoji)
        return self._send_message(payload, save_to_db=save_to_db)

    def send_audio(
        self,
        to: str,
        audio_id_or_url: str,
        reply_to_message_id: OptionalText = None,
        save_to_db: bool = True,  # noqa: FBT001, FBT002
    ) -> dict:
        return self._send_media('audio', to, audio_id_or_url, reply_to_message_id, save_to_db=save_to_db)

    def send_document(  # noqa: PLR0913
        self,
        to: str,
        document_id_or_url: str,
        caption: OptionalText = None,
        filename: OptionalText = None,
        reply_to_message_id: OptionalText = None,
        save_to_db: bool = True,  # noqa: FBT001, FBT002
        bold: bool = False,  # noqa: FBT001, FBT002
        italic: bool = False,  # noqa: FBT001, FBT002
    ) -> dict:
        return self._send_media(
            'document',
            to,
            document_id_or_url,
            reply_to_message_id,
            save_to_db=save_to_db,
            caption=_format_text(caption, bold=bold, italic=italic),
            filename=filename,
        )

    def send_image(  # noqa: PLR0913
        self,
        to: str,
        image_id_or_url: str,
        caption: OptionalText = None,
        reply_to_message_id: OptionalText = None,
        save_to_db: bool = True,  # noqa: FBT001, FBT002
        bold: bool = False,  # noqa: FBT001, FBT002
        italic: bool = False,  # noqa: FBT001, FBT002
    ) -> dict:
        return self._send_media(
            'image',
            to,
            image_id_or_url,
            reply_to_message_id,
            save_to_db=save_to_db,
            caption=_format_text(caption, bold=bold, italic=italic),
        )

    def send_sticker(
        self,
        to: str,
        sticker_id_or_url: str,
        reply_to_message_id: OptionalText = None,
        save_to_db: bool = True,  # noqa: FBT001, FBT002
    ) -> dict:
        return self._send_media('sticker', to, sticker_id_or_url, reply_to_message_id, save_to_db=save_to_db)

    def send_video(  # noqa: PLR0913
        self,
        to: str,
        video_id_or_url: str,
        caption: OptionalText = None,
        reply_to_message_id: OptionalText = None,
        save_to_db: bool = True,  # noqa: FBT001, FBT002
        bold: bool = False,  # noqa: FBT001, FBT002
        italic: bool = False,  # noqa: FBT001, FBT002
    ) -> dict:
        return self._send_media(
            'video',
            to,
            video_id_or_url,
            reply_to_message_id,
            save_to_db=save_to_db,
            caption=_format_text(caption, bold=bold, italic=italic),
        )

    def send_interactive(
        self, to: str, interactive: dict, reply_to_message_id: OptionalText = None, *, save_to_db: bool = True
    ) -> dict:
        message = MessageObject(to, reply_to_message_id=reply_to_message_id)
        return self._send_message(message.interactive(interactive), save_to_db=save_to_db)

    def send_contacts(
        self, to: str, contacts: list[dict], reply_to_message_id: OptionalText = None, *, save_to_db: bool = True
    ) -> dict:
        message = MessageObject(to, reply_to_message_id=reply_to_message_id)
        return self._send_message(message.contacts(contacts), save_to_db=save_to_db)

    def send_template(
        self, to: str, name: str, language_code: str, components: list[dict] | None = None, *, save_to_db: bool = True
    ) -> dict:
        # A template opens a conversation, so it takes no reply_to_message_id; one that needs a reply context is
        # built with MessageObject(to, reply_to_message_id=...).template(...) and sent with post_request.
        return self._send_message(MessageObject(to).template(name, language_code, components), save_to_db=save_to_db)
