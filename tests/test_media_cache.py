import contextlib
import io
import os
import tempfile
import time
import unittest
from unittest import mock

from whatsapp_wrapper import media_utilities

EIGHT_DAYS_SECONDS = 8 * 24 * 3600


class DeleteOldFilesTest(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.old = self.file('old.ogg', age_seconds=EIGHT_DAYS_SECONDS)
        self.new = self.file('new.ogg', age_seconds=0)

    def file(self, name: str, age_seconds: int) -> str:
        path = os.path.join(self.folder.name, name)
        with open(path, 'wb') as f:
            f.write(b'audio')
        when = time.time() - age_seconds
        os.utime(path, (when, when))
        return path

    def clean(self):
        with contextlib.redirect_stdout(io.StringIO()):
            media_utilities.delete_old_files_in_cache(self.folder.name)

    def test_a_deleted_file_is_logged_not_printed(self):
        printed = io.StringIO()
        with self.assertLogs(media_utilities.logger, 'DEBUG') as logs, contextlib.redirect_stdout(printed):
            media_utilities.delete_old_files_in_cache(self.folder.name)
        self.assertEqual(printed.getvalue(), '')
        self.assertEqual(logs.output, ['DEBUG:whatsapp_wrapper.media_utilities:Deleted old file: old.ogg'])

    def test_a_missing_cache_folder_is_logged_not_printed(self):
        printed = io.StringIO()
        with self.assertLogs(media_utilities.logger, 'WARNING') as logs, contextlib.redirect_stdout(printed):
            media_utilities.delete_old_files_in_cache(os.path.join(self.folder.name, 'gone'))
        self.assertEqual(printed.getvalue(), '')
        self.assertEqual(logs.output, ['WARNING:whatsapp_wrapper.media_utilities:Cache directory does not exist.'])

    def test_files_older_than_a_week_go_and_newer_ones_stay(self):
        self.clean()
        self.assertFalse(os.path.exists(self.old))
        self.assertTrue(os.path.exists(self.new))

    def test_a_file_another_cleanup_removed_before_the_stat_is_skipped(self):
        real_getmtime = os.path.getmtime

        def removed_first(path):
            if path == self.old:
                os.remove(path)
            return real_getmtime(path)

        with mock.patch.object(media_utilities.os.path, 'getmtime', side_effect=removed_first):
            self.clean()
        self.assertTrue(os.path.exists(self.new))

    def test_a_file_another_cleanup_removed_before_the_delete_is_skipped(self):
        real_remove = os.remove

        def removed_first(path):
            real_remove(path)
            real_remove(path)

        with mock.patch.object(media_utilities.os, 'remove', side_effect=removed_first):
            self.clean()
        self.assertFalse(os.path.exists(self.old))
        self.assertTrue(os.path.exists(self.new))


if __name__ == '__main__':
    unittest.main()
