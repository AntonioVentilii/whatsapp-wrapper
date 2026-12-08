from __future__ import annotations

import unittest

from whatsapp_wrapper.chat import find_message_chain


def text(body: str, timestamp: int, reply_to: dict | None = None) -> dict:
    message = {'type': 'text', 'text': {'body': body}, 'from': '39123', 'timestamp': timestamp}
    if reply_to is not None:
        message['context'] = reply_to
    return message


class MessageChainTest(unittest.TestCase):
    def test_a_chain_runs_from_the_first_message_to_the_last(self):
        messages = {
            'a': text('one', 1),
            'b': text('two', 2, {'id': 'a'}),
            'c': text('three', 3, {'message_id': 'b'}),
        }
        self.assertEqual([m['body'] for m in find_message_chain(messages, 'c')], ['one', 'two', 'three'])

    def test_a_chain_message_is_its_body_sender_recipient_and_time(self):
        messages = {'a': {**text('one', 1), 'to': '39456'}}
        self.assertEqual(
            find_message_chain(messages, 'a'), [{'body': 'one', 'from': '39123', 'to': '39456', 'timestamp': 1}]
        )

    def test_a_text_without_a_body_is_kept_with_none_as_in_the_history(self):
        messages = {'a': {'type': 'text', 'text': {}, 'timestamp': 1}}
        self.assertEqual(find_message_chain(messages, 'a'), [{'body': None, 'from': None, 'to': None, 'timestamp': 1}])

    def test_a_missing_message_is_an_empty_chain(self):
        self.assertEqual(find_message_chain({}, 'a'), [])

    def test_a_reply_to_a_message_not_kept_stops_the_chain(self):
        messages = {'b': text('two', 2, {'id': 'gone'})}
        self.assertEqual([m['body'] for m in find_message_chain(messages, 'b')], ['two'])

    def test_a_context_without_an_id_stops_the_chain(self):
        messages = {'b': text('two', 2, {})}
        self.assertEqual([m['body'] for m in find_message_chain(messages, 'b')], ['two'])

    def test_a_reply_to_a_media_message_stops_the_chain(self):
        messages = {'a': {'type': 'audio', 'timestamp': 1}, 'b': text('two', 2, {'id': 'a'})}
        self.assertEqual([m['body'] for m in find_message_chain(messages, 'b')], ['two'])

    def test_a_reply_loop_stops_where_it_comes_back(self):
        messages = {'a': text('one', 1, {'id': 'b'}), 'b': text('two', 2, {'id': 'a'})}
        self.assertEqual([m['body'] for m in find_message_chain(messages, 'b')], ['one', 'two'])

    def test_a_long_chain_is_followed_to_its_start(self):
        messages = {'0': text('0', 0)}
        messages.update({str(i): text(str(i), i, {'id': str(i - 1)}) for i in range(1, 5000)})
        chain = find_message_chain(messages, '4999')
        self.assertEqual((len(chain), chain[0]['body'], chain[-1]['body']), (5000, '0', '4999'))


if __name__ == '__main__':
    unittest.main()
