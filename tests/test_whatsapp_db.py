import os
import tempfile
import unittest
from unittest import mock

from tests.support import database
from whatsapp_wrapper import chat, core, whatsapp_db
from whatsapp_wrapper.exceptions import WhatsAppAPIWarning


class BannedUserTest(unittest.TestCase):
    def test_a_banned_user_is_the_data_stored_for_them(self):
        stored = {'phone_number_id': '39123', 'reason': 'Manual ban', 'timestamp': 1.0}
        db = database()
        with mock.patch.object(db, 'get_document_data', return_value=stored, create=True) as read:
            self.assertEqual(db.get_banned_user('39123'), stored)
        read.assert_called_once_with(whatsapp_db.BANNED_USERS_COLLECTION, '39123', with_id=False)


class ConfigureDatabaseTest(unittest.TestCase):
    def test_both_credentials_warn_and_the_path_is_used(self):
        config = {'credential_path': 'key.json', 'credential_encoded_json': 'e30='}
        with mock.patch.object(whatsapp_db, 'WhatsAppDB') as database, self.assertWarnsRegex(
            WhatsAppAPIWarning, 'Using credential path'
        ) as warned:
            whatsapp_db.configure_database(config)
        database.assert_called_once_with(credentials_path='key.json', database=None, backup_folder=None)
        self.assertEqual(warned.filename, __file__)

    def test_both_credentials_given_to_the_client_warn_at_the_clients_construction(self):
        config = {'credential_path': 'key.json', 'credential_encoded_json': 'e30='}
        with mock.patch.object(whatsapp_db, 'WhatsAppDB'), self.assertWarnsRegex(
            WhatsAppAPIWarning, 'Using credential path'
        ) as warned:
            core.WhatsAppAPI('mobile-id', 'token', database_config=config)
        self.assertEqual(warned.filename, __file__)

    def test_the_database_and_backup_folder_are_passed_on(self):
        config = {'credential_path': 'key.json', 'database': 'chats-db', 'backup_folder': 'backups'}
        with mock.patch.object(whatsapp_db, 'WhatsAppDB') as database:
            whatsapp_db.configure_database(config)
        database.assert_called_once_with(credentials_path='key.json', database='chats-db', backup_folder='backups')


class EncodedCredentialsTest(unittest.TestCase):
    def test_a_key_file_is_encoded_as_base64_of_its_text(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, 'key.json')
            with open(path, 'w') as key:
                key.write('{"type": "service_account"}')
            self.assertEqual(whatsapp_db.json_to_encoded_credentials(path), 'eyJ0eXBlIjogInNlcnZpY2VfYWNjb3VudCJ9')

    def test_a_missing_key_file_is_refused(self):
        with self.assertRaisesRegex(ValueError, 'not found'):
            whatsapp_db.json_to_encoded_credentials('no-such-key.json')


class OldImportsTest(unittest.TestCase):
    def test_the_chat_functions_still_import_from_the_database_module(self):
        for name in ('COMPARISONS', 'clean_chat_data', 'find_message_chain', 'message_matches'):
            self.assertIs(getattr(whatsapp_db, name), getattr(chat, name))


if __name__ == '__main__':
    unittest.main()
