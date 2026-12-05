import os
import tempfile

BASE_URL = 'https://graph.facebook.com'

LAST_API_VERSION = 'v19.0'

# How long a call to the Graph API or a media download may wait for the server (to connect, or between two pieces
# of the answer). requests waits forever by default, so one stalled call would hold its thread for good.
REQUEST_TIMEOUT_SECONDS = 30

# How long one ffmpeg conversion may run before it is stopped. An hour of voice (13.5 MB of opus, under WhatsApp's
# 16 MB audio limit) converts to mp3 in about 40 s on a laptop; without a limit a stuck ffmpeg holds its thread
# for good.
AUDIO_CONVERSION_TIMEOUT_SECONDS = 300

CACHE_DIR = os.path.join(tempfile.gettempdir(), "whatsapp_wrapper_cache")
if not os.path.exists(CACHE_DIR):
    os.makedirs(CACHE_DIR)
