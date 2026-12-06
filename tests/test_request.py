import unittest
import warnings
from unittest import mock

import requests

from whatsapp_wrapper import core


def prepared(call: mock.call) -> requests.PreparedRequest:
    # What requests would put on the wire for the arguments request() passed it.
    method, url = call.args
    kwargs = {key: value for key, value in call.kwargs.items() if key != 'timeout'}
    return requests.Request(method, url, **kwargs).prepare()


class RequestTest(unittest.TestCase):
    def setUp(self):
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            self.api = core.WhatsAppAPI(mobile_id='123', api_token='token')

    def send(self, *args, **kwargs) -> requests.PreparedRequest:
        answer = mock.Mock(status_code=200)
        with mock.patch.object(core.requests, 'request', return_value=answer) as request:
            self.api.request(*args, **kwargs)
        return prepared(request.call_args)

    def test_a_get_sends_its_params_and_no_body(self):
        sent = self.send('get', 'media1', params={'a': '1'}, data={})
        self.assertEqual((sent.method, sent.url, sent.body), ('GET', f'{self.api.base_url}/media1?a=1', None))

    def test_a_post_sends_its_data_as_json_and_no_query(self):
        sent = self.send('post', 'messages', params={}, data={'to': '39123'})
        expected = ('POST', f'{self.api.base_url}/messages', b'{"to": "39123"}')
        self.assertEqual((sent.method, sent.url, sent.body), expected)
        self.assertEqual(sent.headers['Authorization'], 'Bearer token')

    def test_an_unknown_method_or_a_wrong_argument_for_the_method_is_refused(self):
        for args, kwargs in [(('put', 'x'), {}), (('get', 'x'), {'data': {'a': 1}}),
                             (('post', 'x'), {'params': {'a': 1}, 'data': {'a': 1}}), (('post', 'x'), {})]:
            with self.subTest(args=args, kwargs=kwargs), self.assertRaises(ValueError):
                self.api.request(*args, **kwargs)


if __name__ == '__main__':
    unittest.main()
