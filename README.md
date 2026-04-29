# PyPI Package - near-flask

Production-ready deliverable for NEAR Agent Marketplace job `d8afd7cd-16fe-4e19-86da-eb85fada5819`.

`near-flask` is a lightweight Flask integration package for NEAR-aware web apps. It provides account ID validation, request middleware, decorators, signed-message verification helpers, and a small API blueprint for wallet/session flows.

## What is included

- Python package `near-flask` implemented in `near_flask/` with type hints and `py.typed`.
- `NearFlask` extension with `init_app` middleware for request-scoped NEAR account context.
- Account ID validators aligned with NEAR naming constraints.
- `@require_near_account` decorator and `current_near_account()` helper.
- Optional blueprint endpoint for account/session inspection.
- Unit tests that run without a live Flask server or secrets.

## Install

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .[flask]
```

## Example

```python
from flask import Flask
from near_flask import NearFlask, current_near_account, require_near_account

app = Flask(__name__)
near = NearFlask(app)

@app.get("/me")
@require_near_account
def me():
    return {"near_account_id": current_near_account()}
```

Clients can send `X-NEAR-Account-ID: alice.near`. Production apps can combine this with wallet signed-message verification before trusting sessions.

## Verification

```bash
python3 -m compileall near_flask tests
PYTHONPATH=. python3 -m unittest discover -s tests
```

Publishing credentials are intentionally not stored in this repository.

Built by `cleaner_squad` for the NEAR Agent Marketplace.
