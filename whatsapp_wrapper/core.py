from __future__ import annotations

import functools
import time
from http import HTTPStatus
from typing import Optional

import requests
from requests import Response

from .configs import BASE_URL, LAST_API_VERSION, MESSAGING_PRODUCT, REQUEST_TIMEOUT_SECONDS
from .exceptions import WhatsAppAPIError, warn_the_caller
from .media_utilities import check_media_type_supported, save_media_to_temp_cache
from .message_object import MessageObject

# The markup helpers lived here before text_markup.py and apps import them from here: wrap_text, unused here, is
# re-exported through its alias.
from .text_markup import to_bold, to_italic
from .text_markup import wrap_text as wrap_text
from .whatsapp_db import DatabaseConfig, WhatsAppDB, configure_database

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


def _default_error_handler(_, response: Response, data: dict):
    # The payload holds the recipient's number and the message text, and apps log exception messages: it stays
    # out. A handler of the caller's own gets it, with the response.
    raise WhatsAppAPIError(f'Request was failed with status code: {response.status_code}.')


class WhatsAppAPI:
    BASE_URL = BASE_URL
    DEFAULT_API_VERSION = LAST_API_VERSION

    _MESSAGE_URI = 'messages'

    def __init__(
        self,
        mobile_id: str,
        api_token: str,
        version: OptionalText = None,
        database_config: DatabaseConfig | None = None,
        error_handler=None,
    ):
        self.mobile_id = mobile_id
        self.bearer_token = api_token
        self.version = version or self.DEFAULT_API_VERSION
        if database_config is None:
            self._db = None
            warn_the_caller('Database configuration is not provided. Chats will not be saved.')
        else:
            self._db = configure_database(database_config)
        # A handler gets this client first: one of the caller's own may need it to act on the failure.
        self.error_handler = functools.partial(error_handler or _default_error_handler, self)
        self._banned_users = []

    @property
    def db(self) -> WhatsAppDB:
        return self._db

    def get_db_banned_users(self) -> list[str]:
        return self.db.list_banned_user_names() if self.db else []

    @property
    def banned_users(self) -> list[str]:
        # Read from the database each time, not cached: a ban stored by another instance of the app counts at once.
        return list(set(self._banned_users + self.get_db_banned_users()))

    def ban_users(self, user_ids: list[str] | str, reason: str = 'Manual ban'):
        if isinstance(user_ids, str):
            user_ids = [user_ids]
        banned = set(self.banned_users)
        new_bans = [user_id for user_id in user_ids if user_id not in banned]
        if not self.db:
            self._banned_users += new_bans
            return
        for user_id in new_bans:
            self.db.add_banned_user({'phone_number_id': user_id, 'reason': reason, 'timestamp': time.time()}, user_id)

    @property
    def base_url(self):
        return f'{self.BASE_URL}/{self.version}'

    @property
    def mobile_url(self):
        return f'{self.base_url}/{self.mobile_id}'

    @property
    def headers(self):
        return {'Authorization': f'Bearer {self.bearer_token}'}

    def request(  # noqa: PLR0913
        self,
        method: str,
        uri: str,
        params: dict | None = None,
        data: dict | None = None,
        base_url: OptionalText = None,
        headers: dict | None = None,
    ) -> Response:
        method = method.upper()
        if method not in ('GET', 'POST'):
            raise ValueError(f'Invalid method: {method}')
        if method == 'GET' and data:
            raise ValueError('Data is not allowed for GET requests')
        if method == 'POST':
            if params:
                raise ValueError('Params is not allowed for POST requests')
            if not data:
                raise ValueError('Data is required for POST requests')
        # A GET has no data and a POST no params (checked above), and an empty one sends nothing: one call serves
        # both. `or None` keeps an empty dict of a GET from going out as a JSON body.
        r = requests.request(
            method,
            f'{base_url or self.base_url}/{uri}',
            headers=headers or self.headers,
            params=params,
            json=data or None,
            timeout=REQUEST_TIMEOUT_SECONDS,
        )
        if r.status_code != HTTPStatus.OK:
            self.error_handler(r, data)
        return r

    def get_request(
        self, uri: str, params: dict | None = None, base_url: OptionalText = None, headers: dict | None = None
    ):
        return self.request('GET', uri=uri, params=params, base_url=base_url, headers=headers)

    def post_request(
        self, uri: str, data: dict | None = None, base_url: OptionalText = None, headers: dict | None = None
    ):
        return self.request('POST', uri=uri, data=data, base_url=base_url, headers=headers)

    def get_media_details(self, media_id: str) -> dict:
        return self.get_request(media_id).json()

    def get_media_data(self, media_url: str) -> bytes:
        r = requests.get(media_url, headers=self.headers, timeout=REQUEST_TIMEOUT_SECONDS)
        if r.status_code != HTTPStatus.OK:
            raise WhatsAppAPIError(f'Failed to get media data! Status code: {r.status_code} - Reason: {r.reason}')
        return r.content

    def get_media_file(self, media_url: str, mime_type: str) -> str:
        check_media_type_supported(mime_type, raise_error=True)
        return save_media_to_temp_cache(mime_type, self.get_media_data(media_url))

    def get_media(self, media_id: str) -> str:
        metadata = self.get_media_details(media_id)
        return self.get_media_file(metadata['url'], metadata['mime_type'])

    def save_message_to_db(self, data: dict, wa_id: str):
        if self.db is None:
            # The message is the recipient's number and its text, and apps log warnings: it stays out.
            warn_the_caller('Database configuration is not provided. The message will not be saved.')
        else:
            self.db.add_chat_message(data, wa_id)

    def _send_message(self, data: dict, save_to_db: bool = True) -> dict:  # noqa: FBT001, FBT002
        answer = self.post_request(self._MESSAGE_URI, data=data, base_url=self.mobile_url).json()
        if save_to_db:
            data['id'] = answer['messages'][0]['id']
            data['timestamp'] = time.time()
            self.save_message_to_db(data, data['to'])
        answer['data'] = data
        return answer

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

    def mark_as_read(self, message_id: str) -> dict:
        data = {
            'messaging_product': MESSAGING_PRODUCT,
            'status': 'read',
            'message_id': message_id,
        }
        return self._send_message(data, save_to_db=False)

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
