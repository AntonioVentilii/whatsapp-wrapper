import unittest
from unittest import mock

from whatsapp_wrapper.message_object import MessageObject
from tests.support import client


class SendMediaTest(unittest.TestCase):
    def setUp(self):
        self.api = client()
        graph = mock.Mock(json=mock.Mock(return_value={'messages': [{'id': 'wamid.1'}]}))
        patcher = mock.patch.object(self.api, 'post_request', return_value=graph)
        self.post = patcher.start()
        self.addCleanup(patcher.stop)

    def sent(self, send, *args, **kwargs) -> dict:
        send('39123', *args, reply_to_message_id='wamid.0', save_to_db=False, **kwargs)
        return self.post.call_args.kwargs['data']

    def test_each_media_sender_sends_its_builders_payload(self):
        message = MessageObject('39123', reply_to_message_id='wamid.0')
        cases = {
            'audio': (self.sent(self.api.send_audio, 'm1'), message.audio('m1')),
            'document': (
                self.sent(self.api.send_document, 'm2', caption='bill', filename='bill.pdf', bold=True),
                message.document('m2', caption='*bill*', filename='bill.pdf'),
            ),
            'image': (self.sent(self.api.send_image, 'm3', caption='look', italic=True), message.image('m3', '_look_')),
            'sticker': (
                self.sent(self.api.send_sticker, 'https://s.example/a.webp'),
                message.sticker('https://s.example/a.webp'),
            ),
            'video': (self.sent(self.api.send_video, 'm4'), message.video('m4')),
        }
        for media_type, (sent, built) in cases.items():
            with self.subTest(media_type=media_type):
                self.assertEqual(sent, built)

    def test_a_saved_media_message_is_stored_for_its_recipient(self):
        self.api._db = mock.Mock()
        self.api.send_image('39123', 'm3')
        self.assertEqual(self.api.db.add_chat_message.call_args.args[1], '39123')


if __name__ == '__main__':
    unittest.main()
