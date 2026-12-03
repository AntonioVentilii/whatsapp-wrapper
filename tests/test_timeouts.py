import unittest
import warnings
from unittest import mock

from whatsapp_wrapper import core
from whatsapp_wrapper.configs import REQUEST_TIMEOUT_SECONDS


def answer(status_code: int = 200) -> mock.Mock:
    return mock.Mock(status_code=status_code, content=b'audio', json=mock.Mock(return_value={}))


class RequestTimeoutTest(unittest.TestCase):
    def setUp(self):
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            self.api = core.WhatsAppAPI(mobile_id='123', api_token='token')

    def test_a_graph_get_has_a_timeout(self):
        with mock.patch.object(core.requests, 'request', return_value=answer()) as request:
            self.api.get_request('media1')
        self.assertEqual(request.call_args.kwargs['timeout'], REQUEST_TIMEOUT_SECONDS)

    def test_a_graph_post_has_a_timeout(self):
        with mock.patch.object(core.requests, 'request', return_value=answer()) as request:
            self.api.post_request('messages', data={'to': '39123'})
        self.assertEqual(request.call_args.kwargs['timeout'], REQUEST_TIMEOUT_SECONDS)

    def test_a_media_download_has_a_timeout(self):
        with mock.patch.object(core.requests, 'get', return_value=answer()) as get:
            self.assertEqual(self.api.get_media_data('https://media.example/1'), b'audio')
        self.assertEqual(get.call_args.kwargs['timeout'], REQUEST_TIMEOUT_SECONDS)


if __name__ == '__main__':
    unittest.main()
