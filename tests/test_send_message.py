import unittest
import warnings
from unittest import mock

from whatsapp_wrapper import core


class SendMessageTest(unittest.TestCase):
    def setUp(self):
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            self.api = core.WhatsAppAPI(mobile_id='123', api_token='token')
        self.api._db = mock.Mock()
        graph = mock.Mock(json=mock.Mock(return_value={'messages': [{'id': 'wamid.1'}]}))
        patcher = mock.patch.object(self.api, 'post_request', return_value=graph)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_a_saved_message_gets_its_id_and_time_and_comes_back_under_data(self):
        with mock.patch.object(core.time, 'time', return_value=1.5):
            answer = self.api.send_text('39123', 'hello')
        sent = answer['data']
        self.assertEqual(answer['messages'], [{'id': 'wamid.1'}])
        self.assertEqual((sent['to'], sent['text']['body'], sent['id'], sent['timestamp']),
                         ('39123', 'hello', 'wamid.1', 1.5))
        self.api.db.add_chat_message.assert_called_once_with(sent, '39123')

    def test_a_message_not_saved_comes_back_without_id_or_time(self):
        answer = self.api.send_text('39123', 'hello', save_to_db=False)
        self.assertNotIn('id', answer['data'])
        self.assertNotIn('timestamp', answer['data'])
        self.api.db.add_chat_message.assert_not_called()

    def test_a_read_receipt_names_the_product_and_the_message_and_is_not_saved(self):
        self.api.mark_as_read('wamid.9')
        payload = {'messaging_product': 'whatsapp', 'status': 'read', 'message_id': 'wamid.9'}
        self.api.post_request.assert_called_once_with('messages', data=payload, base_url=self.api.mobile_url)
        self.api.db.add_chat_message.assert_not_called()


if __name__ == '__main__':
    unittest.main()
