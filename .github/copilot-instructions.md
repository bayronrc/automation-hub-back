# Automation Hub - Copilot Instructions

## Project Overview

Automation Hub is a modular automation platform built with Python and FastAPI.

This project is not a simple collection of scripts. Its purpose is to provide an Automation Engine capable of discovering, loading and executing automation plugins in a standardized way.

The architecture follows SOLID principles and separates responsibilities between the engine, the plugin system and the API layer.

---

## Main Architecture

```text
Frontend (Next.js)
        │
        ▼
FastAPI API
        │
        ▼
Automation Engine
        │
   ┌────┴─────┐
   ▼          ▼
Plugin Loader  Plugin Runner
   │
   ▼
Plugin Registry
   │
   ▼
Plugins
```

---

## Main Components

### Plugin
Every plugin must inherit from the abstract Plugin base class and implement execute(context).

Example:

```python
class MyPlugin(Plugin):
    def execute(self, context: PluginContext) -> PluginResult:
        ...
```

Rules:
- plugins contain business logic only;
- they must not depend on FastAPI or HTTP details;
- they should receive dependencies through PluginContext.

### PluginContext
This object carries everything required during execution, such as inputs, logger, execution_id and working_directory.

### PluginResult
Every execution must return a PluginResult with a consistent structure:
- success
- message
- outputs

### PluginLoader
Responsible for:
- discovering plugins under app/plugins;
- validating their structure;
- reading manifest.json;
- importing the plugin implementation;
- registering the plugin.

### PluginRegistry
Stores the discovered plugins and exposes them for lookup and listing.

### PluginRunner
Responsible only for execution.
It receives a plugin instance, a PluginContext and returns a PluginResult.

---

## Plugin Folder Structure

Every plugin should follow this convention:

```text
app/plugins/
    my_plugin/
        manifest.json
        plugin.py
        README.md
```

The manifest should expose the plugin entrypoint using the format module:ClassName.

---

## Folder Structure

```text
app/
    core/
        plugin.py
        loader.py
        registry.py
        runner.py
    plugins/
    schemas/
    tests/
```

---

## Coding Guidelines

- use pathlib instead of os.path whenever possible;
- prefer dataclasses for simple data containers;
- avoid global state;
- add type hints to public methods;
- keep methods short and focused;
- use dependency injection instead of hardcoded paths;
- keep the engine independent from FastAPI.

---

## Execution Flow

```text
Client request
    ↓
Runner
    ↓
Plugin.execute(context)
    ↓
PluginResult
    ↓
Response
```

---

## Current Implementation Notes

- the base interface is defined in app/core/plugin.py;
- the decorator readFile is used to load file contents from the context before execution;
- PluginContext and PluginResult are implemented as dataclasses in app/schemas/plugin.py;
- the example plugin is located in app/plugins/radicador_fomag/plugin.py.

---

## Future Roadmap

Planned features include:
- dynamic plugin loading;
- plugin configuration;
- execution history;
- SQLite or PostgreSQL persistence;
- authentication and authorization;
- scheduled executions;
- external API integrations;
- file processing;
- RIPS automation;
- PDF generation;
- Playwright and Selenium automation.
