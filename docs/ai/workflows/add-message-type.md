# Add a message type or a send method

As `send_reaction` and the media senders were added ([`core.py:214`](../../../whatsapp_wrapper/core.py)).

1. Read Meta's payload for the type in the
   [messages reference](https://developers.facebook.com/docs/whatsapp/cloud-api/reference/messages).
2. Add a builder to `MessageObject` ([`message_object.py`](../../../whatsapp_wrapper/message_object.py)):
   start from `self.base_data`, set `type` and the type's block, return the dict; a media type goes
   through `_media`. Docstring in the module's `Parameters:` style.
3. Add `send_<type>` to `WhatsAppAPI` ([`core.py`](../../../whatsapp_wrapper/core.py)) with the same
   shape as its neighbours: `to`, the content, `reply_to_message_id: str | None = None`,
   `save_to_db: bool = True`; build with `MessageObject`, send with `_send_message`.
4. A test in `tests/` for the builder's dict and one for the request the send makes
   ([`testing.md`](../testing.md)).
5. The method in [`reusability.md`](../reusability.md) and, when users should know, in the root
   `README.md`.
