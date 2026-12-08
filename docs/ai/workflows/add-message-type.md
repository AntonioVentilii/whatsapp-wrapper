# Add a message type or a send method

As `send_reaction` and the media senders were added ([`senders.py:58`](../../../whatsapp_wrapper/senders.py)).

1. Read Meta's payload for the type in the
   [messages reference](https://developers.facebook.com/docs/whatsapp/cloud-api/reference/messages).
2. Add a builder to `MessageObject` ([`message_object.py`](../../../whatsapp_wrapper/message_object.py)):
   return `self._typed(self.base_data, '<type>', block)` with the type's block; a media type goes
   through `media`. Docstring in the module's `Parameters:` style.
3. Add `send_<type>` to `MessageSenders` ([`senders.py`](../../../whatsapp_wrapper/senders.py)), which
   `WhatsAppAPI` inherits, with the same shape as its neighbours: `to`, the content,
   `reply_to_message_id: OptionalText = None`, then `*, save_to_db: bool = True`, keyword-only so it is
   no positional boolean flag (the older senders keep theirs); build with `MessageObject`, send with
   `_send_message`. A media type
   only passes its arguments to `_send_media`, which builds and sends every media message.
4. A test in `tests/` for the builder's dict and one for the request the send makes
   ([`testing.md`](../testing.md)).
5. The method in [`reusability.md`](../reusability.md) and, when users should know, in the root
   `README.md`.
