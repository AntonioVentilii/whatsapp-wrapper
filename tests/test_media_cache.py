import contextlib
import io
import os
import tempfile
import time
import unittest
from unittest import mock

from whatsapp_wrapper import media_utilities

EIGHT_DAYS_SECONDS = 8 * 24 * 3600
WEEK_SECONDS = 7 * 24 * 3600
# 2026-03-29 01:30 UTC, half an hour after Italy moved its clocks forward: a week back is still on winter time.
AFTER_ROME_SPRING_FORWARD = 1774747800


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

    @unittest.skipUnless(hasattr(time, 'tzset'), 'needs time.tzset to set the time zone')
    def test_a_week_is_counted_in_real_time_across_a_clock_change(self):
        zone = mock.patch.dict(os.environ, {'TZ': 'Europe/Rome'})
        self.addCleanup(time.tzset)
        zone.start()
        self.addCleanup(zone.stop)
        time.tzset()
        now = AFTER_ROME_SPRING_FORWARD
        younger = self.file('younger.ogg', age_seconds=0)
        older = self.file('older.ogg', age_seconds=0)
        os.utime(younger, (now - WEEK_SECONDS + 1800,) * 2)
        os.utime(older, (now - WEEK_SECONDS - 1800,) * 2)
        with mock.patch.object(media_utilities.time, 'time', return_value=now):
            self.clean()
        self.assertTrue(os.path.exists(younger))
        self.assertFalse(os.path.exists(older))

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
