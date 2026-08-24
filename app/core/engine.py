from pathlib import Path

from app.core.loader import PluginLoader
from app.core.registry import PluginRegistry
from app.core.runner import PluginRunner
from app.schemas.plugin import PluginContext


class AutomationEngine:

    def __init__(self, plugins_path: Path) -> None:
        self.loader = PluginLoader(plugins_path)
        self.registry = PluginRegistry()
        self.runner = PluginRunner(self.registry)

    def initialize(self):
        plugins = self.loader.load_all()
        for plugin in plugins:
            self.registry.register(plugin)

    def execute(self, plugin_id: str, context: PluginContext):
        return self.runner.execute(
            plugin_id,
            context,
            self.registry,
        )

    def list_plugins(self):
        return self.registry.list_manifests()
