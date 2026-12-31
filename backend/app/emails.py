"""Email addresses: is one well formed, and do two of them belong to the same mailbox?"""

import re

MAX_EMAIL_LENGTH = 254
_LOCAL = r"[a-z0-9!#$%&'*+/=?^_`{|}~-]+(?:\.[a-z0-9!#$%&'*+/=?^_`{|}~-]+)*"
_LABEL = r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?"
_TOP_LEVEL = r"(?:[a-z]{2,63}|xn--[a-z0-9-]{1,59})"
_EMAIL = re.compile(rf"(?P<local>{_LOCAL})@(?P<domain>(?:{_LABEL}\.)+{_TOP_LEVEL})", re.IGNORECASE)
MAX_LOCAL_LENGTH = 64
GMAIL_DOMAINS = {"gmail.com", "googlemail.com"}


def is_valid_email(email: str) -> bool:
    """Only the form is checked: nothing is sent to the address."""
    match = _EMAIL.fullmatch(email)
    return (
        match is not None
        and len(email) <= MAX_EMAIL_LENGTH
        and len(match["local"]) <= MAX_LOCAL_LENGTH
    )


def mailbox_key(email: str) -> str:
    """The same text for every spelling of one mailbox, so it can have only one account.

    Upper case and a "+tag" never change the mailbox; Gmail also ignores dots.
    """
    local, domain = email.lower().rsplit("@", 1)
    local = local.split("+", 1)[0] or local
    if domain in GMAIL_DOMAINS:
        local, domain = local.replace(".", ""), "gmail.com"
    return f"{local}@{domain}"
