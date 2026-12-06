import unittest
import warnings
from unittest import mock

from whatsapp_wrapper import core
from whatsapp_wrapper.exceptions import WhatsAppAPIError


class LibraryErrorTest(unittest.TestCase):
    def setUp(self):
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            self.api = core.WhatsAppAPI(mobile_id='123', api_token='token')

    def test_a_failed_graph_call_raises_the_librarys_error(self):
        failed = mock.Mock(status_code=400)
        with mock.patch.object(core.requests, 'request', return_value=failed), \
                self.assertRaises(WhatsAppAPIError):
            self.api.get_request('media1')

    def test_a_failed_media_download_raises_the_librarys_error(self):
        failed = mock.Mock(status_code=404, reason='Not Found')
        with mock.patch.object(core.requests, 'get', return_value=failed), \
                self.assertRaisesRegex(WhatsAppAPIError, '404'):
            self.api.get_media_data('https://media.example/1')

    def test_callers_catching_exception_still_catch_it(self):
        self.assertTrue(issubclass(WhatsAppAPIError, Exception))


if __name__ == '__main__':
    unittest.main()
