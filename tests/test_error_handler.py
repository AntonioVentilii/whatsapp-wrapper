import unittest
import warnings
from unittest import mock

from whatsapp_wrapper import core


def answer(status_code: int) -> mock.Mock:
    return mock.Mock(status_code=status_code, json=mock.Mock(return_value={'error': {'code': 100}}))


class ErrorHandlerTest(unittest.TestCase):
    def api(self, error_handler=None) -> core.WhatsAppAPI:
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            return core.WhatsAppAPI(mobile_id='123', api_token='token', error_handler=error_handler)

    def test_a_handler_hears_of_a_failed_call_with_the_api_and_the_data(self):
        seen = []
        api = self.api(lambda wa, response, data: seen.append((wa, response.status_code, data)))
        with mock.patch.object(core.requests, 'request', return_value=answer(400)):
            api.post_request('messages', data={'to': '39123'})
        self.assertEqual(seen, [(api, 400, {'to': '39123'})])

    def test_a_handler_that_does_not_raise_leaves_metas_answer_to_the_caller(self):
        failed = answer(400)
        api = self.api(lambda wa, response, data: None)
        with mock.patch.object(core.requests, 'request', return_value=failed):
            self.assertIs(api.get_request('media1'), failed)

    def test_the_default_handler_raises(self):
        api = self.api()
        with mock.patch.object(core.requests, 'request', return_value=answer(400)), \
                self.assertRaises(Exception):
            api.get_request('media1')


if __name__ == '__main__':
    unittest.main()
