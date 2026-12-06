import os
import stat
import unittest
import uuid
from unittest import mock

from whatsapp_wrapper import media_utilities
from tests.support import cache_in_a_temporary_folder


@unittest.skipUnless(hasattr(os, 'getuid'), 'POSIX modes')
class PrivateMediaFileTest(unittest.TestCase):
    def setUp(self):
        self.dir = cache_in_a_temporary_folder(self)

    def test_saves_the_media_readable_by_its_owner_only(self):
        path = media_utilities.save_media_to_temp_cache('audio/ogg', b'voice')
        with open(path, 'rb') as f:
            self.assertEqual(f.read(), b'voice')
        self.assertEqual(stat.S_IMODE(os.stat(path).st_mode), 0o600)

    def test_never_writes_into_a_file_that_already_exists(self):
        taken, free = uuid.UUID(int=1), uuid.UUID(int=2)
        existing = os.path.join(self.dir, f'{taken}.ogg')
        with open(existing, 'wb') as f:
            f.write(b'someone else')
        with mock.patch('uuid.uuid4', side_effect=[taken, free]):
            path = media_utilities.save_media_to_temp_cache('audio/ogg', b'voice')
        self.assertEqual(path, os.path.join(self.dir, f'{free}.ogg'))
        with open(existing, 'rb') as f:
            self.assertEqual(f.read(), b'someone else')


if __name__ == '__main__':
    unittest.main()
