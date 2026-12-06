import unittest
import warnings
from unittest import mock

from whatsapp_wrapper import core


def sent_payload(send, *args, **kwargs) -> dict:
    answer = mock.Mock(status_code=200, json=mock.Mock(return_value={}))
    with mock.patch.object(core.requests, 'request', return_value=answer) as request:
        send(*args, save_to_db=False, **kwargs)
    return request.call_args.kwargs['json']


class TextFormatTest(unittest.TestCase):
    def setUp(self):
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            self.api = core.WhatsAppAPI(mobile_id='123', api_token='token')

    def test_a_text_is_made_bold_then_italic_line_by_line(self):
        payload = sent_payload(self.api.send_text, '39123', 'one\ntwo', bold=True, italic=True)
        self.assertEqual(payload['text']['body'], '_*one*_\n_*two*_')

    def test_a_caption_is_made_bold_or_italic(self):
        cases = [
            (self.api.send_document, 'document', {'bold': True}, '*note*'),
            (self.api.send_image, 'image', {'italic': True}, '_note_'),
            (self.api.send_video, 'video', {'bold': True, 'italic': True}, '_*note*_'),
        ]
        for send, media_type, flags, caption in cases:
            with self.subTest(media_type=media_type):
                payload = sent_payload(send, '39123', 'media1', caption='note', **flags)
                self.assertEqual(payload[media_type]['caption'], caption)

    def test_a_media_without_a_caption_is_sent_without_one_whatever_the_flags(self):
        payload = sent_payload(self.api.send_image, '39123', 'media1', bold=True, italic=True)
        self.assertNotIn('caption', payload['image'])

    def test_a_text_without_flags_is_sent_as_it_is(self):
        payload = sent_payload(self.api.send_text, '39123', 'plain')
        self.assertEqual(payload['text']['body'], 'plain')


if __name__ == '__main__':
    unittest.main()
