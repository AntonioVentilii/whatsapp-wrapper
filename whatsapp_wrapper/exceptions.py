class WhatsAppAPIWarning(Warning):
    pass


class WhatsAppAPIError(Exception):
    """A Graph API call or a media download that did not succeed."""
