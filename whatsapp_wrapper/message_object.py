from __future__ import annotations

from .configs import MESSAGING_PRODUCT


class MessageObject:
    """
    A class to construct message objects for sending via the WhatsApp Cloud API.

    Attributes:
        to (str): The recipient's identifier.
        reply_to_message_id (str, optional): The ID of the message to reply to. Default is None.
        messaging_product (str, optional): The messaging product, default is `MESSAGING_PRODUCT`.

    Methods:
        base_data: Returns the base data structure for a message.
        text: Constructs a text message payload.
        reaction: Constructs a reaction message payload.
        media: Constructs a media message payload of any media type.
        audio: Constructs an audio message payload.
        document: Constructs a document message payload.
        image: Constructs an image message payload.
        sticker: Constructs a sticker message payload.
        video: Constructs a video message payload.
        location: Constructs a location message payload.
        contacts: Constructs a contacts message payload.
        interactive: Constructs an interactive message payload.
        template: Constructs a template message payload.
    """

    def __init__(self, to: str, reply_to_message_id: str | None = None, messaging_product: str = MESSAGING_PRODUCT):
        """
        Initializes the MessageObject with recipient information and optional reply context.

        Parameters:
            to (str): The recipient's phone number ID.
            reply_to_message_id (str, optional): ID of the message being replied to.
            messaging_product (str, optional): The messaging product, default is `MESSAGING_PRODUCT`.
        """
        self.to = to
        self.reply_to_message_id = reply_to_message_id
        self.messaging_product = messaging_product
        self.recipient_type = 'individual'

    @property
    def _recipient(self) -> dict:
        # Who the message goes to, without the reply context: a reaction names its message in its own block.
        return {
            'to': str(self.to),
            'messaging_product': self.messaging_product,
            'recipient_type': self.recipient_type,
        }

    @staticmethod
    def _typed(data: dict, message_type: str, block: dict | list) -> dict:
        # Graph reads a message's content from the block named after its type.
        data['type'] = message_type
        data[message_type] = block
        return data

    @property
    def base_data(self):
        """
        Constructs the base data structure common to all messages.

        Returns:
            dict: The base data structure for a message.
        """
        data = self._recipient
        if self.reply_to_message_id:
            data['context'] = {'message_id': self.reply_to_message_id}
        return data

    def text(self, text: str, preview_url: bool = True) -> dict:  # noqa: FBT001, FBT002
        """
        Constructs a payload for sending a text message.

        Parameters:
            text (str): The message body.
            preview_url (bool, optional): Whether to preview URLs in the message. Defaults to True.

        Returns:
            dict: The payload for a text message.
        """
        return self._typed(self.base_data, 'text', {'preview_url': preview_url, 'body': text})

    def reaction(self, emoji: str) -> dict:
        """
        Constructs a payload for sending a reaction to a message.

        Parameters:
            emoji (str): The emoji used for the reaction.

        Returns:
            dict: The payload for a reaction message.

        Raises:
            ValueError: If `reply_to_message_id` is None or empty, as it's required for reaction messages.
        """
        if not self.reply_to_message_id:
            raise ValueError('reply_to_message_id is required for reaction message type.')
        return self._typed(self._recipient, 'reaction', {'message_id': self.reply_to_message_id, 'emoji': emoji})

    def media(
        self, media_type: str, media_id_or_url: str, caption: str | None = None, filename: str | None = None
    ) -> dict:
        """
        Constructs a payload for sending a media message of any media type.

        Parameters:
            media_type (str): The type of media (audio, document, image, sticker, video).
            media_id_or_url (str): The ID or URL of the media.
            caption (str, optional): The caption for the media. Default is None.
            filename (str, optional): The filename for the media. Default is None.

        Returns:
            dict: The payload for a media message.
        """
        handle_type = 'link' if media_id_or_url.startswith(('https://', 'http://')) else 'id'
        block = {handle_type: media_id_or_url}
        if caption:
            block['caption'] = caption
        if filename:
            block['filename'] = filename
        return self._typed(self.base_data, media_type, block)

    def audio(self, audio_id_or_url: str) -> dict:
        """
        Constructs a payload for sending an audio message.

        Parameters:
            audio_id_or_url (str): The ID or URL of the audio to send.

        Returns:
            dict: The payload for an audio message.
        """
        return self.media('audio', audio_id_or_url)

    def document(self, document_id_or_url: str, caption: str | None = None, filename: str | None = None) -> dict:
        """
        Constructs a payload for sending a document message.

        Parameters:
            document_id_or_url (str): The ID or URL of the document to send.
            caption (str, optional): The caption for the document. Default is None.
            filename (str, optional): The filename for the document. Default is None.

        Returns:
            dict: The payload for a document message.
        """
        return self.media('document', document_id_or_url, caption, filename)

    def image(self, image_id_or_url: str, caption: str | None = None) -> dict:
        """
        Constructs a payload for sending an image message.

        Parameters:
            image_id_or_url (str): The ID or URL of the image to send.
            caption (str, optional): The caption for the image. Default is None.

        Returns:
            dict: The payload for an image message.
        """
        return self.media('image', image_id_or_url, caption)

    def sticker(self, sticker_id_or_url: str) -> dict:
        """
        Constructs a payload for sending a sticker message.

        Parameters:
            sticker_id_or_url (str): The ID or URL of the sticker to send.

        Returns:
            dict: The payload for a sticker message.
        """
        return self.media('sticker', sticker_id_or_url)

    def video(self, video_id_or_url: str, caption: str | None = None) -> dict:
        """
        Constructs a payload for sending a video message.

        Parameters:
            video_id_or_url (str): The ID or URL of the video to send.
            caption (str, optional): The caption for the video. Default is None.

        Returns:
            dict: The payload for a video message.
        """
        return self.media('video', video_id_or_url, caption)

    def location(self, latitude: float, longitude: float, name: str, address: str) -> dict:
        """
        Constructs a payload for sending a location message.

        Parameters:
            latitude (float): The latitude of the location.
            longitude (float): The longitude of the location.
            name (str): The name of the location.
            address (str): The address of the location.

        Returns:
            dict: The payload for a location message.
        """
        block = {'latitude': latitude, 'longitude': longitude, 'name': name, 'address': address}
        return self._typed(self.base_data, 'location', block)

    def contacts(self, contacts: list[dict]) -> dict:
        """
        Constructs a payload for sending one or more contact cards.

        Parameters:
            contacts (list[dict]): The contacts, each in Meta's contact format (`name`, `phones`, `emails`, ...).

        Returns:
            dict: The payload for a contacts message.
        """
        return self._typed(self.base_data, 'contacts', contacts)

    def interactive(self, interactive: dict) -> dict:
        """
        Constructs a payload for sending an interactive message (buttons, a list, a call to action).

        Parameters:
            interactive (dict): The interactive block in Meta's format (`type`, `body`, `action`, ...).

        Returns:
            dict: The payload for an interactive message.
        """
        return self._typed(self.base_data, 'interactive', interactive)

    def template(self, name: str, language_code: str, components: list[dict] | None = None) -> dict:
        """
        Constructs a payload for sending a message template approved in WhatsApp Manager.

        Parameters:
            name (str): The template's name.
            language_code (str): The code of the template's language, such as `en_US`.
            components (list[dict], optional): The values for the template's parameters, in Meta's format.

        Returns:
            dict: The payload for a template message.
        """
        block = {'name': name, 'language': {'code': language_code}}
        if components is not None:
            block['components'] = components
        return self._typed(self.base_data, 'template', block)
