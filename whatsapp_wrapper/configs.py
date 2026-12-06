import contextlib
import os
import stat
import tempfile
import threading

BASE_URL = 'https://graph.facebook.com'

LAST_API_VERSION = 'v19.0'

# Every message call to the Cloud API names its product.
MESSAGING_PRODUCT    =    'whatsapp'

# How long a call to the Graph API or a media download may wait for the server (to connect, or between two pieces
# of the answer). requests waits forever by default, so one stalled call would hold its thread for good.
REQUEST_TIMEOUT_SECONDS = 30

# How long one ffmpeg conversion may run before it is stopped. An hour of voice (13.5 MB of opus, under WhatsApp's
# 16 MB audio limit) converts to mp3 in about 40 s on a laptop; without a limit a stuck ffmpeg holds its thread
# for good.
AUDIO_CONVERSION_TIMEOUT_SECONDS = 300

CACHE_DIR_NAME = 'whatsapp_wrapper_cache'


def private_cache_dir() -> str:
    # The folder has a fixed name in the temp dir other local users share: another user could create it first, or
    # read what lands in it. It is used only if it is a real folder of ours, closed to everyone else; otherwise a
    # new folder of our own.
    path = os.path.join(tempfile.gettempdir(), CACHE_DIR_NAME)
    with contextlib.suppress(FileExistsError):
        os.mkdir(path, 0o700)
    info = os.lstat(path)
    owned = not hasattr(os, 'getuid') or info.st_uid == os.getuid()
    if not stat.S_ISDIR(info.st_mode) or not owned:
        return tempfile.mkdtemp(prefix=f'{CACHE_DIR_NAME}_')
    if info.st_mode & 0o077:
        os.chmod(path, 0o700)
    return path


_cache_dir = None
_cache_dir_lock = threading.Lock()


def cache_dir() -> str:
    # Made at first use, not when the package is imported: an import touches nothing on disk. Made once, under a
    # lock: two threads that ask first together must not each make a folder of their own.
    global _cache_dir
    with _cache_dir_lock:
        if _cache_dir is None:
            _cache_dir = private_cache_dir()
        return _cache_dir


def __getattr__(name: str):
    # CACHE_DIR is public and apps may read it: it still reads as a constant, made at first use too.
    if name == 'CACHE_DIR':
        return cache_dir()
    raise AttributeError(f'module {__name__!r} has no attribute {name!r}')


def open_private_for_writing(path: str):
    # For a file only this user may read, such as the Firestore key: never written through a link someone left
    # under that name, and 0600 even when an older version left the file readable by others.
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC | getattr(os, 'O_NOFOLLOW', 0), 0o600)
    if hasattr(os, 'fchmod'):
        os.fchmod(fd, 0o600)
    return os.fdopen(fd, 'w')
