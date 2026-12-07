import base64
import concurrent.futures
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import time
import unittest
from unittest import mock

from tests.support import cache_in_a_temporary_folder
from whatsapp_wrapper import configs, whatsapp_db


def mode(path: str) -> int:
    return stat.S_IMODE(os.lstat(path).st_mode)


@unittest.skipUnless(hasattr(os, 'getuid'), 'POSIX owners and modes')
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


class LazyCacheDirTest(unittest.TestCase):
    def test_importing_the_package_creates_no_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = {**os.environ, 'TMPDIR': tmp, 'TEMP': tmp, 'TMP': tmp}
            subprocess.run([sys.executable, '-W', 'ignore', '-c', 'import whatsapp_wrapper'], env=env, check=True)
            self.assertEqual(os.listdir(tmp), [])

    def setUp(self):
        patcher = mock.patch.object(configs, '_cache_dir', None)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_the_folder_is_made_once_and_cache_dir_still_reads_as_a_constant(self):
        with mock.patch.object(configs, 'private_cache_dir', return_value='/cache') as make:
            self.assertEqual((configs.cache_dir(), configs.cache_dir(), configs.CACHE_DIR), ('/cache',) * 3)
        make.assert_called_once_with()

    def test_threads_asking_first_together_get_one_folder(self):
        made = iter(['/cache-1', '/cache-2', '/cache-3', '/cache-4'])

        def slow_make():
            time.sleep(0.05)
            return next(made)

        with mock.patch.object(
            configs, 'private_cache_dir', side_effect=slow_make
        ), concurrent.futures.ThreadPoolExecutor(4) as pool:
            folders = set(pool.map(lambda _: configs.cache_dir(), range(4)))
        self.assertEqual(folders, {'/cache-1'})


@unittest.skipUnless(hasattr(os, 'getuid'), 'POSIX owners and modes')
class CredentialsFileTest(unittest.TestCase):
    def setUp(self):
        self.dir = cache_in_a_temporary_folder(self)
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
