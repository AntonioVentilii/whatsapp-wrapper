"""What several test modules build the same way."""
from __future__ import annotations

import warnings

from whatsapp_wrapper import core, whatsapp_db


def client(cls: type[core.WhatsAppAPI] = core.WhatsAppAPI, **kwargs) -> core.WhatsAppAPI:
    # A client without a database warns that chats will not be saved: expected here, and not what is tested.
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        return cls(mobile_id='123', api_token='token', **kwargs)


def database() -> whatsapp_db.WhatsAppDB:
    # Firestore is never reached: the instance is built without __init__ and its reads are mocked.
    return whatsapp_db.WhatsAppDB.__new__(whatsapp_db.WhatsAppDB)
