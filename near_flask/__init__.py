"""Flask integration helpers for NEAR account aware apps."""

from .accounts import is_valid_near_account, normalize_account_id, parse_account_header
from .auth import current_near_account, require_near_account, verify_signed_message_payload
from .extension import NearFlask

__all__ = [
    "NearFlask",
    "current_near_account",
    "is_valid_near_account",
    "normalize_account_id",
    "parse_account_header",
    "require_near_account",
    "verify_signed_message_payload",
]

__version__ = "0.1.0"
