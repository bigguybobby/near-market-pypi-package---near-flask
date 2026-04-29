# Validation

Minimal checks intended for this marketplace submission:

```bash
python3 -m compileall near_flask tests
PYTHONPATH=. python3 -m unittest discover -s tests
```

The core package imports without Flask installed. Runtime route decorators, blueprints, and middleware require `pip install near-flask[flask]`.
