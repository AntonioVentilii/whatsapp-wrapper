import unittest
from unittest import mock

from whatsapp_wrapper import whatsapp_db


def database() -> whatsapp_db.WhatsAppDB:
    # Firestore is never reached: the instance is built without __init__ and its reads are mocked.
    return whatsapp_db.WhatsAppDB.__new__(whatsapp_db.WhatsAppDB)


class BannedUserTest(unittest.TestCase):
    def test_a_banned_user_is_the_data_stored_for_them(self):
        stored = {'phone_number_id': '39123', 'reason': 'Manual ban', 'timestamp': 1.0}
        db = database()
        with mock.patch.object(db, 'get_document_data', return_value=stored, create=True) as read:
            self.assertEqual(db.get_banned_user('39123'), stored)
        read.assert_called_once_with(whatsapp_db.BANNED_USERS_COLLECTION, '39123', with_id=False)


if __name__ == '__main__':
    unittest.main()
