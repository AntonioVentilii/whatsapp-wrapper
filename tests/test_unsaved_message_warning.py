import unittest
import warnings

from whatsapp_wrapper import core
from whatsapp_wrapper.exceptions import WhatsAppAPIWarning


class UnsavedMessageWarningTest(unittest.TestCase):
    def test_a_message_not_saved_is_warned_about_without_its_content(self):
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            api = core.WhatsAppAPI('mobile-id', 'token')
        payload = {'to': '+15550001111', 'type': 'text', 'text': {'body': 'a private message'}}
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter('always')
            api.save_message_to_db(payload, '+15550001111')
        self.assertEqual([w.category for w in caught], [WhatsAppAPIWarning])
        message = str(caught[0].message)
        self.assertIn('not be saved', message)
        self.assertNotIn('+15550001111', message)
        self.assertNotIn('a private message', message)

    def test_a_client_without_a_database_warns_that_chats_are_not_saved(self):
        with self.assertWarnsRegex(WhatsAppAPIWarning, 'Chats will not be saved'):
            core.WhatsAppAPI('mobile-id', 'token')


if __name__ == '__main__':
    unittest.main()
