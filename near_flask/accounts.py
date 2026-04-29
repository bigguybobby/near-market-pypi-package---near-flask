from __future__ import annotations

import re
from collections.abc import Mapping

_ACCOUNT_RE = re.compile(r"^(?=.{2,64}$)(?!.*\.\.)(?!.*--)(?!.*__)[a-z0-9]+(?:[._-][a-z0-9]+)*$")
_IMPLICIT_RE = re.compile(r"^[0-9a-f]{64}$")


def normalize_account_id(account_id: str) -> str:
    value = account_id.strip().lower()
    if not value:
        raise ValueError("account_id is required")
    return value


def is_valid_near_account(account_id: str, *, allow_implicit: bool = True) -> bool:
    try:
        value = normalize_account_id(account_id)
    except ValueError:
        return False
    if allow_implicit and _IMPLICIT_RE.fullmatch(value):
        return True
    if "." not in value and len(value) < 2:
        return False
    return bool(_ACCOUNT_RE.fullmatch(value))


def parse_account_header(headers: Mapping[str, str], header_name: str = "X-NEAR-Account-ID") -> str | None:
    value = headers.get(header_name) or headers.get(header_name.lower())
    if not value:
        return None
    account_id = normalize_account_id(value)
    if not is_valid_near_account(account_id):
        raise ValueError(f"invalid NEAR account id: {account_id}")
    return account_id
