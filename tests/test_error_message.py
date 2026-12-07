import unittest
from unittest import mock

from tests.support import client
from whatsapp_wrapper import core


class DefaultErrorMessageTest(unittest.TestCase):
    def test_a_failed_call_names_its_status_without_the_payload(self):
        api = client()
        payload = {'to': '+15550001111', 'text': {'body': 'a private message'}}
        answer = mock.Mock(status_code=400)
        with mock.patch.object(core.requests, 'request', return_value=answer):
            with self.assertRaises(Exception) as raised:
                api.post_request('messages', data=payload)
        message = str(raised.exception)
        self.assertIn('400', message)
        self.assertNotIn('+15550001111', message)
        self.assertNotIn('a private message', message)


if __name__ == '__main__':
    unittest.main()
