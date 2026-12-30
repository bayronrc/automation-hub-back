from pathlib import Path

from app.core.loader import PluginLoader
from app.core.registry import PluginRegistry
from app.core.runner import PluginRunner
from app.schemas.plugin import PluginContext, PluginManifest, PluginResult, RegisteredPlugin


class AutomationEngine:
    def __init__(self, plugins_path: Path) -> None:
        self.loader = PluginLoader(plugins_path)
        self.registry = PluginRegistry()
        self.runner = PluginRunner(self.registry)

    def initialize(self) -> None:
        self.registry.clear()
        for plugin in self.loader.load_all():
            self.registry.register(plugin)

    def get_plugin(self, plugin_id: str) -> RegisteredPlugin | None:
        return self.registry.get(plugin_id)

    def execute(self, plugin_id: str, context: PluginContext) -> PluginResult:
        return self.runner.execute(plugin_id, context, self.registry)

    def list_plugins(self) -> list[PluginManifest]:
        return self.registry.list_manifests()
