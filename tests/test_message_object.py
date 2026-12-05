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


if __name__ == '__main__':
    unittest.main()
