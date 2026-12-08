import unittest
from unittest import mock

from tests.support import client
from whatsapp_wrapper import core


class SendMessageTest(unittest.TestCase):
    def setUp(self):
        self.api = client()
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
        self.assertEqual(
            (sent['to'], sent['text']['body'], sent['id'], sent['timestamp']), ('39123', 'hello', 'wamid.1', 1.5)
        )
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

    def test_an_interactive_message_posts_its_block_and_is_saved(self):
        block = {'type': 'button', 'body': {'text': 'Confirm?'}, 'action': {'buttons': []}}
        answer = self.api.send_interactive('39123', block, reply_to_message_id='wamid.0')
        payload = self.api.post_request.call_args.kwargs['data']
        self.assertEqual(
            (payload['to'], payload['type'], payload['interactive'], payload['context']),
            ('39123', 'interactive', block, {'message_id': 'wamid.0'}),
        )
        self.assertIs(answer['data'], payload)
        self.api.db.add_chat_message.assert_called_once_with(payload, '39123')

    def test_contact_cards_post_their_list_and_are_saved(self):
        cards = [
            {'name': {'formatted_name': 'Ada Lovelace', 'first_name': 'Ada'}, 'phones': [{'phone': '+15550001111'}]}
        ]
        answer = self.api.send_contacts('39123', cards)
        payload = self.api.post_request.call_args.kwargs['data']
        self.assertEqual((payload['to'], payload['type'], payload['contacts']), ('39123', 'contacts', cards))
        self.assertNotIn('context', payload)
        self.assertIs(answer['data'], payload)
        self.api.db.add_chat_message.assert_called_once_with(payload, '39123')

    def test_a_template_posts_its_name_language_and_values_and_is_saved(self):
        components = [{'type': 'body', 'parameters': [{'type': 'text', 'text': '42'}]}]
        answer = self.api.send_template('39123', 'order_ready', 'it', components)
        payload = self.api.post_request.call_args.kwargs['data']
        block = {'name': 'order_ready', 'language': {'code': 'it'}, 'components': components}
        self.assertEqual((payload['to'], payload['type'], payload['template']), ('39123', 'template', block))
        self.assertIs(answer['data'], payload)
        self.api.db.add_chat_message.assert_called_once_with(payload, '39123')


if __name__ == '__main__':
    unittest.main()
