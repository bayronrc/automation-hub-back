# Development Guide

## Environment

The project targets Python 3.13 or later.

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Useful Commands

```bash
python -m unittest -v tests.test_plugin_engine
python main.py
```

## Notes for Contributors

- Keep plugin loading logic in `app/core`.
- Keep plugin business logic inside `app/plugins`.
- Prefer `pathlib.Path` over string path handling.
- Use the dataclasses in `app/schemas/plugin.py` instead of introducing parallel models.

## Known Gap

The repository currently contains FastAPI and Uvicorn dependencies, but the HTTP API layer is not wired into `main.py` yet. If you add API endpoints, document them in a new API section or dedicated file.
