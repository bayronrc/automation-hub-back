from abc import ABC, abstractmethod
from functools import wraps
from pathlib import Path
from typing import Any, Callable

from app.schemas.plugin import PluginContext, PluginResult

class Plugin(ABC):
    """Clase Base para todos los plugins"""

    @abstractmethod
    def execute(self, context: PluginContext) -> PluginResult:
        pass
