from __future__ import annotations

import base64
import functools
import hashlib
import hmac
import json
from collections.abc import Callable, Mapping
from typing import Any, TypeVar, cast

from .accounts import parse_account_header

F = TypeVar("F", bound=Callable[..., Any])


def current_near_account() -> str | None:
    """Return request-scoped NEAR account id when Flask is installed/active."""
    try:
        from flask import g
    except Exception:
        return None
    return cast(str | None, getattr(g, "near_account_id", None))


def extract_near_account(headers: Mapping[str, str], header_name: str = "X-NEAR-Account-ID") -> str | None:
    return parse_account_header(headers, header_name=header_name)


def require_near_account(func: F) -> F:
    """Flask route decorator requiring `g.near_account_id` to be set."""

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        try:
            from flask import abort
        except Exception as exc:  # pragma: no cover - only when Flask missing in app runtime
            raise RuntimeError("near-flask[flask] is required for route decorators") from exc
        if not current_near_account():
            abort(401, "missing or invalid NEAR account")
        return func(*args, **kwargs)

    return cast(F, wrapper)


def verify_signed_message_payload(payload: str | bytes, signature_b64: str, secret: str) -> bool:
    """Verify an HMAC envelope for server-issued wallet session payloads.

    This is intentionally a server-session helper, not an ed25519 wallet-signature
    verifier. Apps can store wallet-verified account IDs in signed cookies or
    headers and use this function to protect those headers between services.
    """
    raw = payload if isinstance(payload, bytes) else payload.encode("utf-8")
    expected = hmac.new(secret.encode("utf-8"), raw, hashlib.sha256).digest()
    try:
        provided = base64.b64decode(signature_b64, validate=True)
    except Exception:
        return False
    return hmac.compare_digest(expected, provided)


def encode_session(account_id: str, secret: str, extra: dict[str, Any] | None = None) -> tuple[str, str]:
    payload = json.dumps({"account_id": account_id, **(extra or {})}, separators=(",", ":"), sort_keys=True)
    signature = hmac.new(secret.encode("utf-8"), payload.encode("utf-8"), hashlib.sha256).digest()
    return payload, base64.b64encode(signature).decode("ascii")
