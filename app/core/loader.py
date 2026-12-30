import json
from importlib import import_module
from pathlib import Path

from app.core.plugin import Plugin
from app.schemas.plugin import PluginManifest, RegisteredPlugin


class PluginLoader:
    def __init__(self, plugins_path: Path) -> None:
        self.plugins_path = plugins_path

    def load_all(self) -> list[RegisteredPlugin]:
        if not self.plugins_path.exists():
            return []

        plugins: list[RegisteredPlugin] = []
        for plugin_dir in sorted(self.plugins_path.iterdir()):
            if not plugin_dir.is_dir():
                continue

            manifest_path = plugin_dir / "manifest.json"
            if not manifest_path.exists():
                continue

            manifest_data = json.loads(manifest_path.read_text(encoding="utf-8"))
            entrypoint = manifest_data.get("entrypoint", "")
            if ":" not in entrypoint:
                raise ValueError(
                    f"Invalid entrypoint '{entrypoint}' in {manifest_path}. Expected 'module:ClassName'."
                )

            manifest = PluginManifest(
                id=manifest_data.get("id", plugin_dir.name),
                name=manifest_data.get("name", plugin_dir.name),
                version=manifest_data.get("version", "1.0.0"),
                entrypoint=entrypoint,
                description=manifest_data.get("description", ""),
                author=manifest_data.get("author", ""),
                category=manifest_data.get("category", ""),
                inputs=manifest_data.get("inputs", []),
            )

            module_name, class_name = entrypoint.split(":", 1)
            module = import_module(f"app.plugins.{plugin_dir.name}.{module_name}")
            plugin_class = getattr(module, class_name)
            if not isinstance(plugin_class, type) or not issubclass(plugin_class, Plugin):
                raise TypeError(
                    f"Plugin class '{entrypoint}' in {plugin_dir.name} must inherit from Plugin."
                )

            instance = plugin_class()
            plugins.append(
                RegisteredPlugin(
                    manifest=manifest,
                    instance=instance,
                    path=plugin_dir,
                )
            )

        return plugins
