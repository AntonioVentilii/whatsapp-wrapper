import unittest
import warnings
from unittest import mock

from whatsapp_wrapper import core


class BanUsersTest(unittest.TestCase):
    def setUp(self):
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            self.api = core.WhatsAppAPI(mobile_id='123', api_token='token')
        self.db = mock.Mock()
        self.db.list_banned_user_names.return_value = ['39001']
        self.api._db = self.db

    def test_the_banned_list_is_read_once_for_many_users(self):
        self.api.ban_users(['39001', '39002', '39003'])
        self.db.list_banned_user_names.assert_called_once_with()

    def test_only_users_not_yet_banned_are_written(self):
        self.api.ban_users(['39001', '39002'], reason='Spam')
        self.assertEqual([c.args[1] for c in self.db.add_banned_user.call_args_list], ['39002'])
        self.assertEqual(self.db.add_banned_user.call_args.args[0]['reason'], 'Spam')

    def test_without_a_database_bans_stay_in_memory(self):
        self.api._db = None
        self.api.ban_users('39002')
        self.api.ban_users(['39002', '39003'])
        self.assertEqual(sorted(self.api.banned_users), ['39002', '39003'])


if __name__ == '__main__':
    unittest.main()
