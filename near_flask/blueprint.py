from __future__ import annotations

from .auth import current_near_account, require_near_account


def create_near_blueprint(name: str = "near"):
    try:
        from flask import Blueprint, jsonify
    except Exception as exc:  # pragma: no cover
        raise RuntimeError("near-flask[flask] is required for blueprints") from exc

    bp = Blueprint(name, __name__)

    @bp.get("/near/session")
    @require_near_account
    def session():
        return jsonify({"near_account_id": current_near_account()})

    return bp
