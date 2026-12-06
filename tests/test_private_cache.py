import base64
import os
import shutil
import stat
import tempfile
import unittest
from unittest import mock

from whatsapp_wrapper import configs, whatsapp_db


def mode(path: str) -> int:
    return stat.S_IMODE(os.lstat(path).st_mode)


@unittest.skipUnless(hasattr(os, 'getuid'), "POSIX owners and modes")
class PrivateCacheDirTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        patcher = mock.patch('tempfile.gettempdir', return_value=self.tmp)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.path = os.path.join(self.tmp, configs.CACHE_DIR_NAME)

    def test_creates_the_folder_closed_to_others(self):
        self.assertEqual(configs.private_cache_dir(), self.path)
        self.assertEqual(mode(self.path) & 0o077, 0)

    def test_closes_a_folder_of_ours_left_open_by_an_older_version(self):
        os.mkdir(self.path)
        os.chmod(self.path, 0o755)
        self.assertEqual(configs.private_cache_dir(), self.path)
        self.assertEqual(mode(self.path), 0o700)

    def test_never_uses_a_link_in_place_of_the_folder(self):
        elsewhere = tempfile.mkdtemp(dir=self.tmp)
        os.symlink(elsewhere, self.path)
        used = configs.private_cache_dir()
        self.assertNotEqual(used, self.path)
        self.assertNotEqual(os.path.realpath(used), os.path.realpath(elsewhere))
        self.assertEqual(mode(used) & 0o077, 0)

    def test_never_uses_a_folder_someone_else_owns(self):
        os.mkdir(self.path, 0o777)
        with mock.patch('os.getuid', return_value=os.getuid() + 1):
            used = configs.private_cache_dir()
        self.assertNotEqual(used, self.path)
        self.assertEqual(mode(used) & 0o077, 0)


@unittest.skipUnless(hasattr(os, 'getuid'), "POSIX owners and modes")
class CredentialsFileTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.dir, ignore_errors=True)
        patcher = mock.patch.object(whatsapp_db, 'CACHE_DIR', self.dir)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.key = '{"type": "service_account"}'
        self.encoded = base64.b64encode(self.key.encode()).decode()

    def test_writes_the_key_readable_by_its_owner_only(self):
        path = whatsapp_db.encoded_credentials_to_json(self.encoded)
        with open(path) as f:
            self.assertEqual(f.read(), self.key)
        self.assertEqual(mode(path), 0o600)

    def test_closes_a_key_file_an_older_version_left_open(self):
        path = os.path.join(self.dir, 'firestore_credentials.json')
        with open(path, 'w') as f:
            f.write('old')
        os.chmod(path, 0o644)
        whatsapp_db.encoded_credentials_to_json(self.encoded)
        self.assertEqual(mode(path), 0o600)
        with open(path) as f:
            self.assertEqual(f.read(), self.key)

    def test_never_writes_the_key_through_a_link(self):
        target = os.path.join(self.dir, 'target')
        with open(target, 'w') as f:
            f.write('untouched')
        os.symlink(target, os.path.join(self.dir, 'firestore_credentials.json'))
        with self.assertRaises(OSError):
            whatsapp_db.encoded_credentials_to_json(self.encoded)
        with open(target) as f:
            self.assertEqual(f.read(), 'untouched')


if __name__ == '__main__':
    unittest.main()
