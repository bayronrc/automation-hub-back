# Architecture Overview

## Purpose

This backend provides a small plugin execution engine. The design separates discovery, registration, and execution so each part can evolve independently.

## Main Layers

### Entry point

`main.py` creates an `AutomationEngine`, loads plugins from `app/plugins`, executes one plugin, and prints the result. It is currently a local runner, not an HTTP API entry point.

### Core engine

- `app/core/loader.py` discovers plugin folders, reads `manifest.json`, imports the implementation, and instantiates the plugin.
- `app/core/registry.py` stores registered plugins by id and exposes lookup helpers.
- `app/core/runner.py` resolves a plugin from the registry and executes it with a `PluginContext`.
- `app/core/engine.py` composes loader, registry, and runner into a single orchestration facade.

### Shared schemas

`app/schemas/plugin.py` defines the dataclasses used by the engine:

- `PluginContext` for inputs, logger, execution metadata, and working directory.
- `PluginResult` for execution output.
- `PluginManifest` for plugin metadata.
- `RegisteredPlugin` for the loaded manifest plus instantiated object.

### Plugins

Each plugin lives under `app/plugins/<plugin_name>` and is loaded dynamically from its manifest. Plugins must implement the base `Plugin.execute(context)` contract.

### Decorators

`app/core/decorators.py` contains `read_file`, a helper decorator that reads a file path from `PluginContext.inputs` and injects the file content back into the same context before execution continues.

## Execution Flow

1. Create the engine with the plugins directory.
2. Load all plugin folders and build `RegisteredPlugin` instances.
3. Register each plugin in memory.
4. Resolve the requested plugin by id.
5. Execute the plugin with a `PluginContext`.
6. Return a `PluginResult` or a failure result if the plugin is missing or raises an exception.

## Current Constraints

- Plugin discovery depends on a valid `manifest.json` in every plugin folder.
- The manifest `entrypoint` must point to an importable module and class inside that plugin folder.
- The runner currently catches generic exceptions and converts them into failed results.
