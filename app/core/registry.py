from pathlib import Path

from app.schemas.plugin import PluginManifest, RegisteredPlugin


class PluginRegistry:
    def __init__(self) -> None:
        self._plugins: dict[str, RegisteredPlugin] = {}

    def register(self, plugin: RegisteredPlugin) -> None:
        self._plugins[plugin.manifest.id] = plugin

    def get(self, plugin_id: str) -> RegisteredPlugin | None:
        return self._plugins.get(plugin_id)

    def has_plugin(self, plugin_id: str) -> bool:
        return plugin_id in self._plugins

    def list_manifests(self) -> list[PluginManifest]:
        return [plugin.manifest for plugin in self._plugins.values()]

    def list_plugins(self) -> list[RegisteredPlugin]:
        return list(self._plugins.values())

    def clear(self) -> None:
        self._plugins.clear()
