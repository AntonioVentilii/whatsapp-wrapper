import os
import sys
import warnings


class WhatsAppAPIWarning(Warning):
    """Something the caller should know that is not an error, such as a message not saved."""


class WhatsAppAPIError(Exception):
    """A Graph API call or a media download that did not succeed."""


_PACKAGE_DIR = os.path.dirname(os.path.abspath(__file__))


def warn_the_caller(message: str) -> None:
    """Warns with `WhatsAppAPIWarning` at the first line outside this package that led here.

    A fixed `stacklevel` points at the library whenever its own calls are one deeper (`send_text` saving a message,
    `WhatsAppAPI` configuring its database). Python 3.12's `skip_file_prefixes` does this; 3.8 has only `stacklevel`.
    """
    frame = sys._getframe(1)
    level = 2
    while frame is not None and os.path.dirname(os.path.abspath(frame.f_code.co_filename)) == _PACKAGE_DIR:
        frame = frame.f_back
        level += 1
    warnings.warn(message, WhatsAppAPIWarning, stacklevel=level)
