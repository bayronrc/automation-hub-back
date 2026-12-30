# Automation Hub Backend

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688?logo=fastapi&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker&logoColor=white)
![Architecture](https://img.shields.io/badge/Architecture-Plugin_Engine-6f42c1)

Modular Python automation engine that discovers, registers, and executes manifest-driven plugins — exposed through a thin FastAPI HTTP layer.

New automations are added by dropping a folder with `manifest.json` + `plugin.py` into `app/plugins/` with **zero changes to the core engine**.

---

## Architecture

```mermaid
flowchart LR
    Client["HTTP Client / UI / CLI"]
    API["FastAPI Layer<br/>(main.py)"]
    Engine["AutomationEngine"]
    Loader["PluginLoader<br/>(manifest.json)"]
    Registry["PluginRegistry"]
    Runner["PluginRunner<br/>(error isolation)"]
    Plugins["app/plugins/*<br/>(Plugin ABC)"]

    Client --> API
    API --> Engine
    Engine --> Loader
    Engine --> Registry
    Engine --> Runner
    Loader --> Plugins
    Runner --> Plugins
```

### Documentation & ADRs

- [ARCHITECTURE.md](ARCHITECTURE.md) — Core layer responsibilities
- [PLUGINS.md](PLUGINS.md) — Contract and guide for creating plugins
- [DEVELOPMENT.md](DEVELOPMENT.md) — Local development workflow
- [.github/DECISIONS.MD](.github/DECISIONS.MD) — 10 Architecture Decision Records (ADR-001 to ADR-010)

---

## Built-in Plugins

| ID | Category | Description |
| :--- | :--- | :--- |
| `csv_summary` | Data | Parses CSV text or files and returns row counts, column headers, and missing-value metrics. |
| `radicador_fomag` | RIPS | Reference plugin demonstrating `@read_file` input injection and standardized `PluginResult` output. |

---

## API Endpoints

| Method | Path | Description |
| :--- | :--- | :--- |
| `GET` | `/health` | Health check and loaded plugin count |
| `GET` | `/plugins` | List manifests for all discovered plugins |
| `GET` | `/plugins/{plugin_id}` | Get manifest details for a single plugin |
| `POST` | `/plugins/{plugin_id}/execute` | Execute a plugin with JSON `inputs` and return a tracked `execution_id` |

Interactive Swagger docs are served at `/`.

### Example Execution

```bash
curl -X POST http://localhost:8000/plugins/csv_summary/execute \
  -H "Content-Type: application/json" \
  -d '{"inputs": {"csv_text": "id,name,email\n1,Ana,ana@example.com\n2,Luis,\n"}}'
```

---

## Getting Started

### Local with `uv`

```bash
uv sync --dev
uv run uvicorn main:app --reload
```

### With Docker

```bash
docker build -t automation-hub-back .
docker run -p 8000:8000 automation-hub-back
```

### Lint & Tests

```bash
uv run ruff check app tests main.py
uv run pytest -v
```

---

## Author

**Bayron Rosero** — Backend Engineer (Python & TypeScript)
- Portfolio: [bayronrc.vercel.app](https://bayronrc.vercel.app)
- LinkedIn: [linkedin.com/in/bayron](https://www.linkedin.com/in/bayron/)
- GitHub: [@bayronrc](https://github.com/bayronrc)
