import os
import subprocess
import tempfile
import unittest
from unittest import mock

from whatsapp_wrapper import audio_utilities
from whatsapp_wrapper.configs import AUDIO_CONVERSION_TIMEOUT_SECONDS


def convert(error=None, earlier_output=None):
    # A fake ffmpeg writes part of its output file, then fails with `error` (or finishes the file without one).
    # Returns what convert_audio raised, the output's content (None if there is none) and the files left over.
    with tempfile.TemporaryDirectory() as folder:
        output = os.path.join(folder, 'voice.mp3')
        if earlier_output is not None:
            with open(output, 'wb') as earlier:
                earlier.write(earlier_output)

        def run(arguments, **kwargs):
            with open(arguments[-1], 'wb') as written:
                written.write(b'half an mp3' if error is not None else b'an mp3')
            if error is not None:
                raise error
            return kwargs

        raised = None
        with mock.patch.object(audio_utilities, 'get_ffmpeg_path', return_value='ffmpeg'), mock.patch.object(
            audio_utilities.subprocess, 'run', side_effect=run
        ) as ffmpeg:
            try:
                audio_utilities.convert_audio(os.path.join(folder, 'voice.ogg'), output)
            except Exception as e:
                raised = e
        content = None
        if os.path.exists(output):
            with open(output, 'rb') as result:
                content = result.read()
        return raised, content, sorted(os.listdir(folder)), ffmpeg


class ConvertAudioTest(unittest.TestCase):
    def test_a_conversion_has_a_time_limit(self):
        *_, ffmpeg = convert()
        self.assertEqual(ffmpeg.call_args.kwargs['timeout'], AUDIO_CONVERSION_TIMEOUT_SECONDS)

    def test_a_good_run_writes_the_output_and_nothing_else(self):
        self.assertEqual(convert()[:3], (None, b'an mp3', ['voice.mp3']))


class FailedConversionTest(unittest.TestCase):
    def test_a_failed_run_raises_its_error_and_leaves_no_file(self):
        error = subprocess.CalledProcessError(1, 'ffmpeg')
        self.assertEqual(convert(error)[:3], (error, None, []))

    def test_a_run_over_the_time_limit_raises_its_error_and_leaves_no_file(self):
        error = subprocess.TimeoutExpired('ffmpeg', AUDIO_CONVERSION_TIMEOUT_SECONDS)
        self.assertEqual(convert(error)[:3], (error, None, []))

    def test_a_failed_run_keeps_an_earlier_output(self):
        error = subprocess.CalledProcessError(1, 'ffmpeg')
        self.assertEqual(
            convert(error, earlier_output=b'the earlier mp3')[:3], (error, b'the earlier mp3', ['voice.mp3'])
        )

    def test_a_cleanup_that_fails_does_not_hide_the_error(self):
        error = subprocess.CalledProcessError(1, 'ffmpeg')
        with mock.patch.object(audio_utilities.os, 'remove', side_effect=PermissionError):
            self.assertIs(convert(error)[0], error)


if __name__ == '__main__':
    unittest.main()
