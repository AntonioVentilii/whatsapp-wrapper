import unittest

from whatsapp_wrapper.message_object import MessageObject


class MediaHandleTest(unittest.TestCase):
    def setUp(self):
        self.message = MessageObject('39123')

    def test_an_https_url_is_a_link(self):
        self.assertEqual(self.message.audio('https://media.example/a.ogg')['audio'],
                         {'link': 'https://media.example/a.ogg'})

    def test_an_http_url_is_a_link(self):
        self.assertEqual(self.message.audio('http://media.example/a.ogg')['audio'],
                         {'link': 'http://media.example/a.ogg'})

    def test_a_media_id_is_an_id(self):
        self.assertEqual(self.message.audio('1234567890')['audio'], {'id': '1234567890'})

    def test_an_id_that_contains_https_is_still_an_id(self):
        self.assertEqual(self.message.sticker('id-https-1')['sticker'], {'id': 'id-https-1'})


if __name__ == '__main__':
    unittest.main()
