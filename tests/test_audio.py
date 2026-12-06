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


if __name__ == '__main__':
    unittest.main()
