from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .accounts import parse_account_header


@dataclass(slots=True)
class NearFlask:
    """Flask extension that attaches `g.near_account_id` from a configured header."""

    app: Any | None = None
    header_name: str = "X-NEAR-Account-ID"
    strict: bool = False

    def __post_init__(self) -> None:
        if self.app is not None:
            self.init_app(self.app)

    def init_app(self, app: Any) -> None:
        app.config.setdefault("NEAR_ACCOUNT_HEADER", self.header_name)
        app.config.setdefault("NEAR_ACCOUNT_STRICT", self.strict)
        app.extensions = getattr(app, "extensions", {})
        app.extensions["near_flask"] = self

        @app.before_request
        def _load_near_account() -> None:
            from flask import abort, g, request

            header = app.config["NEAR_ACCOUNT_HEADER"]
            try:
                g.near_account_id = parse_account_header(request.headers, header_name=header)
            except ValueError as exc:
                if app.config["NEAR_ACCOUNT_STRICT"]:
                    abort(400, str(exc))
                g.near_account_id = None

    def account_context(self, headers: dict[str, str]) -> str | None:
        """Pure helper used by tests and non-Flask adapters."""
        return parse_account_header(headers, self.header_name)
