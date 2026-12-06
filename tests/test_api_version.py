import unittest
import warnings

from whatsapp_wrapper import core
from whatsapp_wrapper.configs import LAST_API_VERSION


def client(cls=core.WhatsAppAPI, **kwargs) -> core.WhatsAppAPI:
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        return cls('123', 'token', **kwargs)


class ApiVersionTest(unittest.TestCase):
    def test_without_a_version_the_client_uses_the_last_one(self):
        self.assertEqual(client().version, LAST_API_VERSION)

    def test_a_version_given_is_used(self):
        self.assertEqual(client(version='v20.0').base_url, f'{core.WhatsAppAPI.BASE_URL}/v20.0')

    def test_without_a_version_a_subclass_uses_its_own_default(self):
        class Pinned(core.WhatsAppAPI):
            DEFAULT_API_VERSION = 'v18.0'

        self.assertEqual(client(Pinned).version, 'v18.0')


if __name__ == '__main__':
    unittest.main()
