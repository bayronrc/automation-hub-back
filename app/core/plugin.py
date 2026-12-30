from abc import ABC, abstractmethod

from app.schemas.plugin import PluginContext, PluginResult


class Plugin(ABC):
    """Base class for all Automation Hub plugins."""

    @abstractmethod
    def execute(self, context: PluginContext) -> PluginResult:
        """Execute plugin business logic using the provided context."""
