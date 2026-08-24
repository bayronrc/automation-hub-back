from app.core.registry import PluginRegistry
from app.schemas.plugin import PluginContext, PluginResult


class PluginRunner:

    def __init__(self, registry: PluginRegistry):
        self.registry = registry

    def execute(self, plugin_id: str, context: PluginContext, registry: PluginRegistry) -> PluginResult:
        plugin = registry.get(plugin_id)
        if plugin is None:
            return PluginResult(success=False, message=f"Plugin no encontrado: {plugin_id}", outputs=[])

        try:
            return plugin.instance.execute(context)
        except Exception as exc:
            return PluginResult(success=False, message=str(exc), outputs=[])
