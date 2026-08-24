import json
from importlib import import_module
from pathlib import Path
from typing import Any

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
            manifest = PluginManifest(
                id=manifest_data.get("id", plugin_dir.name),
                name=manifest_data.get("name", plugin_dir.name),
                version=manifest_data.get("version", "1.0.0"),
                entrypoint=manifest_data.get("entrypoint", ""),
            )

            module_name, class_name = manifest.entrypoint.split(":", 1)
            module = import_module(f"app.plugins.{plugin_dir.name}.{module_name}")
            plugin_class = getattr(module, class_name)
            instance = plugin_class()

            plugins.append(
                RegisteredPlugin(
                    manifest=manifest,
                    instance=instance,
                    path=plugin_dir,
                )
            )

        return plugins
