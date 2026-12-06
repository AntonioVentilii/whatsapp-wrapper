import unittest
from unittest import mock

from tests.support import database


class ConversationHistoryTest(unittest.TestCase):
    def test_the_history_is_the_text_messages_in_time_order(self):
        chat = {
            'b': {'type': 'text', 'text': {'body': 'two'}, 'from': '39123', 'timestamp': '20'},
            'c': {'type': 'audio', 'audio': {'id': 'm1'}, 'timestamp': '15'},
            'a': {'type': 'text', 'text': {'body': 'one'}, 'to': '39123', 'timestamp': 10},
        }
        db = database()
        with mock.patch.object(db, 'get_chat', return_value=chat):
            history = db.get_conversation_history('39123')
        self.assertEqual(
            history,
            [
                {'body': 'one', 'from': None, 'to': '39123', 'timestamp': 10},
                {'body': 'two', 'from': '39123', 'to': None, 'timestamp': '20'},
            ],
        )


if __name__ == '__main__':
    unittest.main()
