import unittest

from whatsapp_wrapper.message_object import MessageObject


class MediaPayloadTest(unittest.TestCase):
    def setUp(self):
        self.message = MessageObject('39123')

    def test_an_image_caption_goes_under_image(self):
        payload = self.message.image('media1', caption='Look')
        self.assertEqual(payload['image'], {'id': 'media1', 'caption': 'Look'})

    def test_a_document_caption_and_filename_go_under_document(self):
        payload = self.message.document('media1', caption='The bill', filename='bill.pdf')
        self.assertEqual(payload['type'], 'document')
        self.assertEqual(payload['document'], {'id': 'media1', 'caption': 'The bill', 'filename': 'bill.pdf'})
        self.assertNotIn('image', payload)

    def test_a_video_caption_goes_under_video(self):
        payload = self.message.video('https://media.example/v.mp4', caption='Watch')
        self.assertEqual(payload['video'], {'link': 'https://media.example/v.mp4', 'caption': 'Watch'})
        self.assertNotIn('image', payload)


class ReactionPayloadTest(unittest.TestCase):
    def test_a_reaction_points_at_the_message_it_reacts_to(self):
        payload = MessageObject('39123', reply_to_message_id='wamid.1').reaction('👍')
        self.assertEqual(payload['reaction'], {'message_id': 'wamid.1', 'emoji': '👍'})
        self.assertNotIn('context', payload)

    def test_a_reaction_payload_is_the_recipient_and_the_reaction(self):
        payload = MessageObject('39123', reply_to_message_id='wamid.1').reaction('👍')
        self.assertEqual(list(payload.items()), [
            ('to', '39123'), ('messaging_product', 'whatsapp'), ('recipient_type', 'individual'),
            ('type', 'reaction'), ('reaction', {'message_id': 'wamid.1', 'emoji': '👍'}),
        ])

    def test_a_reply_carries_the_context_of_the_message_it_answers(self):
        payload = MessageObject('39123', reply_to_message_id='wamid.1').text('ok')
        self.assertEqual(payload['context'], {'message_id': 'wamid.1'})

    def test_a_reaction_without_a_message_to_react_to_is_refused(self):
        for missing in (None, ''):
            with self.subTest(reply_to_message_id=missing), self.assertRaises(ValueError):
                MessageObject('39123', reply_to_message_id=missing).reaction('👍')


if __name__ == '__main__':
    unittest.main()
