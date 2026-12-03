import os
import tempfile

BASE_URL = 'https://graph.facebook.com'

LAST_API_VERSION = 'v19.0'

# How long a call to the Graph API or a media download may wait for the server (to connect, or between two pieces
# of the answer). requests waits forever by default, so one stalled call would hold its thread for good.
REQUEST_TIMEOUT_SECONDS = 30

CACHE_DIR = os.path.join(tempfile.gettempdir(), "whatsapp_wrapper_cache")
if not os.path.exists(CACHE_DIR):
    os.makedirs(CACHE_DIR)
