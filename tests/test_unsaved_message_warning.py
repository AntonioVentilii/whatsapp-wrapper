import unittest
import warnings
from unittest import mock

from tests.support import client
from whatsapp_wrapper import core
from whatsapp_wrapper.exceptions import WhatsAppAPIWarning


class UnsavedMessageWarningTest(unittest.TestCase):
    def test_a_message_not_saved_is_warned_about_without_its_content(self):
        api = client()
        payload = {'to': '+15550001111', 'type': 'text', 'text': {'body': 'a private message'}}
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter('always')
            api.save_message_to_db(payload, '+15550001111')
        self.assertEqual([w.category for w in caught], [WhatsAppAPIWarning])
        message = str(caught[0].message)
        self.assertIn('not be saved', message)
        self.assertNotIn('+15550001111', message)
        self.assertNotIn('a private message', message)
        self.assertEqual(caught[0].filename, __file__)

    def test_a_message_sent_without_a_database_is_warned_about_at_the_send_call(self):
        api = client()
        sent = mock.Mock(status_code=200, json=mock.Mock(return_value={'messages': [{'id': 'wamid.1'}]}))
        with mock.patch.object(core.requests, 'request', return_value=sent), self.assertWarnsRegex(
            WhatsAppAPIWarning, 'not be saved'
        ) as warned:
            api.send_text('+15550001111', 'hello')
        self.assertEqual(warned.filename, __file__)

    def test_a_client_without_a_database_warns_that_chats_are_not_saved(self):
        with self.assertWarnsRegex(WhatsAppAPIWarning, 'Chats will not be saved') as warned:
            core.WhatsAppAPI('mobile-id', 'token')
        self.assertEqual(warned.filename, __file__)


if __name__ == '__main__':
    unittest.main()
