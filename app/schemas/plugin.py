from dataclasses import dataclass, field
from logging import Logger
from pathlib import Path
from typing import Any


@dataclass
class PluginContext:
    inputs: dict[str, Any] = field(default_factory=dict)
    success: bool = True
    working_directory: Path | None = None
    execution_id: str | None = None
    logger: Logger | None = None


@dataclass
class PluginResult:
    success: bool = True
    message: str = ""
    outputs: list[str] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class PluginManifest:
    id: str
    name: str
    version: str = "1.0.0"
    entrypoint: str = ""
    description: str = ""
    author: str = ""
    category: str = ""
    inputs: list[dict[str, Any]] = field(default_factory=list)


@dataclass
class RegisteredPlugin:
    manifest: PluginManifest
    instance: Any
    path: Path
