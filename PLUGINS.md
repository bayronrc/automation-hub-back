# Plugin Guide

## Folder Convention

Each plugin should follow this structure:

```text
app/plugins/
  my_plugin/
    manifest.json
    plugin.py
    README.md
```

## Manifest

The loader reads `manifest.json` and expects at least these fields:

- `id`
- `name`
- `version`
- `entrypoint`

The `entrypoint` must use the format `module:ClassName`.

## Plugin Contract

Plugins inherit from `app.core.plugin.Plugin` and implement:

```python
def execute(self, context: PluginContext) -> PluginResult:
    ...
```

The plugin should only contain business logic. HTTP concerns, request parsing, and transport-specific code belong outside the plugin.

## Context and Result

`PluginContext` carries the data needed for execution:

- `inputs` for user data or file paths
- `working_directory` for filesystem operations
- `execution_id` for tracing
- `logger` for structured logging

`PluginResult` returns:

- `success`
- `message`
- `outputs`

## File Reading Helper

The `read_file` decorator in `app/core/decorators.py` reads a file path from `context.inputs`, loads the file contents, and stores the text back into the context under a derived key.

Use it when a plugin needs to transform a file path into text content before running its main logic.

## Example Flow

1. A caller places a file path in `PluginContext.inputs`.
2. The decorator loads the file content.
3. The plugin executes with the enriched context.
4. The plugin returns a `PluginResult`.

## Testing Notes

The backend tests exercise the engine components together. When adding a new plugin, include at least one test that validates loading, registration, and execution.
