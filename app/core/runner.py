from app.core.registry import PluginRegistry
from app.schemas.plugin import PluginContext, PluginResult


class PluginRunner:
    def __init__(self, registry: PluginRegistry | None = None) -> None:
        self.registry = registry

    def execute(
        self,
        plugin_id: str,
        context: PluginContext,
        registry: PluginRegistry | None = None,
    ) -> PluginResult:
        active_registry = registry or self.registry
        if active_registry is None:
            raise ValueError("No PluginRegistry provided to PluginRunner.")

        plugin = active_registry.get(plugin_id)
        if plugin is None:
            return PluginResult(success=False, message=f"Plugin not found: {plugin_id}", outputs=[])

        try:
            return plugin.instance.execute(context)
        except Exception as exc:
            return PluginResult(success=False, message=str(exc), outputs=[])
