from __future__ import annotations

import contextlib
import logging
import os
import time
import uuid
from datetime import timedelta
from mimetypes import guess_extension

from . import configs

logger = logging.getLogger(__name__)

supported_types = {
    'audio': ['audio/aac', 'audio/mp4', 'audio/mpeg', 'audio/amr', 'audio/ogg'],
    'document': [
        'text/plain',
        'application/pdf',
        'application/vnd.ms-powerpoint',
        'application/msword',
        'application/vnd.ms-excel',
        'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
        'application/vnd.openxmlformats-officedocument.presentationml.presentation',
        'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
    ],
    'image': ['image/jpeg', 'image/png'],
    'video': ['video/mp4', 'video/3gp'],
    'sticker': ['image/webp'],
}
flat_supported_types = [item for sublist in supported_types.values() for item in sublist]

type_to_extension = {
    'audio/ogg': '.ogg',
}


def check_media_type_supported(mime_type: str, raise_error: bool = False) -> bool:  # noqa: FBT001, FBT002
    supported = mime_type in flat_supported_types
    if not supported and raise_error:
        raise ValueError(f"MIME type '{mime_type}' is not supported.")
    return supported


def delete_old_files_in_cache(cache_dir: str | None = None):
    cache_dir = cache_dir or configs.cache_dir()
    if not os.path.exists(cache_dir):
        logger.warning('Cache directory does not exist.')
        return
    # Seconds since the epoch, not local wall-clock times: a clock change in the week does not move the cutoff.
    cutoff = time.time() - timedelta(weeks=1).total_seconds()
    for filename in os.listdir(cache_dir):
        file_path = os.path.join(cache_dir, filename)
        # Another save, cleaning the cache at the same time, may get to this file first.
        with contextlib.suppress(FileNotFoundError):
            if os.path.getmtime(file_path) < cutoff:
                os.remove(file_path)
                logger.debug('Deleted old file: %s', filename)


def save_media_to_temp_cache(mime_type: str, binary_data: bytes) -> str:
    folder = configs.cache_dir()
    delete_old_files_in_cache(folder)
    file_extension = type_to_extension.get(mime_type, guess_extension(mime_type) or '.bin')
    # A user's media is readable by this user only, and a new file never opens one that already exists.
    while True:
        file_path = os.path.join(folder, f'{uuid.uuid4()}{file_extension}')
        with contextlib.suppress(FileExistsError):
            fd = os.open(file_path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
            break
    with os.fdopen(fd, 'wb') as file:
        file.write(binary_data)
    return file_path
