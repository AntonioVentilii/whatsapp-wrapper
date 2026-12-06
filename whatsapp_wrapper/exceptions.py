class WhatsAppAPIWarning(Warning):
    """Something the caller should know that is not an error, such as a message not saved."""


class WhatsAppAPIError(Exception):
    """A Graph API call or a media download that did not succeed."""
