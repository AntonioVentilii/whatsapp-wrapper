import unittest

from whatsapp_wrapper.message_object import MessageObject

CONTACTS = [{'name': {'formatted_name': 'Ada Lovelace', 'first_name': 'Ada'}, 'phones': [{'phone': '+15550001111'}]}]
INTERACTIVE = {
    'type': 'button',
    'body': {'text': 'Confirm?'},
    'action': {'buttons': [{'type': 'reply', 'reply': {'id': 'yes', 'title': 'Yes'}}]},
}
COMPONENTS = [{'type': 'body', 'parameters': [{'type': 'text', 'text': '42'}]}]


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


class PayloadShapeTest(unittest.TestCase):
    # Each payload is the recipient fields, the reply context when there is one, then the type and its block.
    def test_each_message_type_carries_its_block_under_its_type(self):
        message = MessageObject('39123', reply_to_message_id='wamid.1')
        head = [
            ('to', '39123'),
            ('messaging_product', 'whatsapp'),
            ('recipient_type', 'individual'),
            ('context', {'message_id': 'wamid.1'}),
        ]
        cases = {
            'text': (message.text('hi', preview_url=False), {'preview_url': False, 'body': 'hi'}),
            'audio': (message.audio('m1'), {'id': 'm1'}),
            'sticker': (message.sticker('https://s.example/a.webp'), {'link': 'https://s.example/a.webp'}),
            'location': (
                message.location(1.5, 2.5, 'Home', 'Via Roma 1'),
                {'latitude': 1.5, 'longitude': 2.5, 'name': 'Home', 'address': 'Via Roma 1'},
            ),
            'contacts': (message.contacts(CONTACTS), CONTACTS),
            'interactive': (message.interactive(INTERACTIVE), INTERACTIVE),
            'template': (
                message.template('order_ready', 'it', components=COMPONENTS),
                {'name': 'order_ready', 'language': {'code': 'it'}, 'components': COMPONENTS},
            ),
        }
        for message_type, (payload, block) in cases.items():
            with self.subTest(message_type=message_type):
                self.assertEqual(list(payload.items()), [*head, ('type', message_type), (message_type, block)])

    def test_a_template_without_components_carries_none(self):
        payload = MessageObject('39123').template('hello_world', 'en_US')
        self.assertEqual(payload['template'], {'name': 'hello_world', 'language': {'code': 'en_US'}})


class ReactionPayloadTest(unittest.TestCase):
    def test_a_reaction_points_at_the_message_it_reacts_to(self):
        payload = MessageObject('39123', reply_to_message_id='wamid.1').reaction('👍')
        self.assertEqual(payload['reaction'], {'message_id': 'wamid.1', 'emoji': '👍'})
        self.assertNotIn('context', payload)

    def test_a_reaction_payload_is_the_recipient_and_the_reaction(self):
        payload = MessageObject('39123', reply_to_message_id='wamid.1').reaction('👍')
        self.assertEqual(
            list(payload.items()),
            [
                ('to', '39123'),
                ('messaging_product', 'whatsapp'),
                ('recipient_type', 'individual'),
                ('type', 'reaction'),
                ('reaction', {'message_id': 'wamid.1', 'emoji': '👍'}),
            ],
        )

    def test_a_reply_carries_the_context_of_the_message_it_answers(self):
        payload = MessageObject('39123', reply_to_message_id='wamid.1').text('ok')
        self.assertEqual(payload['context'], {'message_id': 'wamid.1'})

    def test_a_reaction_without_a_message_to_react_to_is_refused(self):
        for missing in (None, ''):
            with self.subTest(reply_to_message_id=missing), self.assertRaises(ValueError):
                MessageObject('39123', reply_to_message_id=missing).reaction('👍')


if __name__ == '__main__':
    unittest.main()
