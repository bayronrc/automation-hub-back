from functools import wraps
from pathlib import Path
from typing import Any, Callable

from app.schemas.plugin import PluginContext, PluginResult


def read_file(input_name: str, output_name: str | None = None, encoding: str = "utf-8") -> Callable[[Callable[[PluginContext], PluginResult]], Callable[[Any, PluginContext], PluginResult]]:
    """Lee un archivo desde context.inputs y lo expone en context.inputs con un nombre de salida."""

    def decorator(func: Callable[[PluginContext], PluginResult]) -> Callable[[Any, PluginContext], PluginResult]:
        @wraps(func)
        def wrapper(self: Any, context: PluginContext) -> PluginResult:
            if input_name in context.inputs and context.inputs[input_name] is not None:
                file_path = Path(str(context.inputs[input_name]))
                if not file_path.exists():
                    raise FileNotFoundError(f"El archivo no existe: {file_path}")

                target_name = output_name or f"{input_name}_content"
                context.inputs[target_name] = file_path.read_text(encoding=encoding)

            return func(self, context) # type: ignore

        return wrapper

    return decorator
