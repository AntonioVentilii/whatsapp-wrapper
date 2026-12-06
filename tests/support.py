"""What several test modules build the same way."""

from __future__ import annotations

import shutil
import tempfile
import unittest
import warnings
from unittest import mock

from whatsapp_wrapper import configs, core, whatsapp_db


def client(cls: type[core.WhatsAppAPI] = core.WhatsAppAPI, **kwargs) -> core.WhatsAppAPI:
    # A client without a database warns that chats will not be saved: expected here, and not what is tested.
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        return cls(mobile_id='123', api_token='token', **kwargs)


def database() -> whatsapp_db.WhatsAppDB:
    # Firestore is never reached: the instance is built without __init__ and its reads are mocked.
    return whatsapp_db.WhatsAppDB.__new__(whatsapp_db.WhatsAppDB)


def cache_in_a_temporary_folder(test: unittest.TestCase) -> str:
    # The library's cache folder, for one test: a new temporary folder, removed after it.
    folder = tempfile.mkdtemp()
    test.addCleanup(shutil.rmtree, folder, ignore_errors=True)
    patcher = mock.patch.object(configs, 'cache_dir', return_value=folder)
    patcher.start()
    test.addCleanup(patcher.stop)
    return folder
