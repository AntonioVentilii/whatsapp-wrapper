import os
import subprocess
import tempfile
import unittest
from unittest import mock

from whatsapp_wrapper import audio_utilities
from whatsapp_wrapper.configs import AUDIO_CONVERSION_TIMEOUT_SECONDS


class ConvertAudioTest(unittest.TestCase):
    def test_a_conversion_has_a_time_limit(self):
        with mock.patch.object(audio_utilities, 'get_ffmpeg_path', return_value='ffmpeg'), \
                mock.patch.object(audio_utilities.subprocess, 'run') as run:
            audio_utilities.convert_audio('voice.ogg', 'voice.mp3')
        self.assertEqual(run.call_args.kwargs['timeout'], AUDIO_CONVERSION_TIMEOUT_SECONDS)


def convert(error=None):
    # ffmpeg writes part of the output, then fails with `error` (or succeeds without one). Returns what
    # convert_audio raised and whether the output file is still there.
    with tempfile.TemporaryDirectory() as folder:
        output = os.path.join(folder, 'voice.mp3')

        def run(*_args, **_kwargs):
            with open(output, 'wb') as partial:
                partial.write(b'half an mp3')
            if error is not None:
                raise error

        raised = None
        with mock.patch.object(audio_utilities, 'get_ffmpeg_path', return_value='ffmpeg'), \
                mock.patch.object(audio_utilities.subprocess, 'run', side_effect=run):
            try:
                audio_utilities.convert_audio(os.path.join(folder, 'voice.ogg'), output)
            except Exception as e:
                raised = e
        return raised, os.path.exists(output)


class FailedConversionTest(unittest.TestCase):
    def test_a_failed_run_raises_and_leaves_no_output(self):
        error = subprocess.CalledProcessError(1, 'ffmpeg')
        self.assertEqual(convert(error), (error, False))

    def test_a_run_over_the_time_limit_raises_and_leaves_no_output(self):
        error = subprocess.TimeoutExpired('ffmpeg', AUDIO_CONVERSION_TIMEOUT_SECONDS)
        self.assertEqual(convert(error), (error, False))

    def test_a_good_run_keeps_its_output(self):
        self.assertEqual(convert(), (None, True))


if __name__ == '__main__':
    unittest.main()
