import logging
from contextlib import asynccontextmanager
from dataclasses import asdict
from pathlib import Path
from typing import Any
from uuid import uuid4

import uvicorn
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

from app.core.engine import AutomationEngine
from app.schemas.plugin import PluginContext

logger = logging.getLogger(__name__)
PLUGINS_DIR = Path(__file__).resolve().parent / "app" / "plugins"
engine = AutomationEngine(PLUGINS_DIR)


@asynccontextmanager
async def lifespan(_app: FastAPI):
    engine.initialize()
    logger.info("Loaded %d plugin(s) from %s", len(engine.list_plugins()), PLUGINS_DIR)
    yield


class ExecutePluginRequest(BaseModel):
    inputs: dict[str, Any] = Field(default_factory=dict)


app = FastAPI(
    title="Automation Hub API",
    description=(
        "Modular plugin execution engine that auto-discovers manifest-driven automations "
        "and exposes them via a clean REST API."
    ),
    version="1.0.0",
    docs_url="/",
    lifespan=lifespan,
)


@app.get("/health", tags=["health"])
def health_check() -> dict[str, Any]:
    return {"status": "ok", "plugins_loaded": len(engine.list_plugins())}


@app.get("/plugins", tags=["plugins"])
def list_plugins() -> list[dict[str, Any]]:
    return [asdict(manifest) for manifest in engine.list_plugins()]


@app.get("/plugins/{plugin_id}", tags=["plugins"])
def get_plugin(plugin_id: str) -> dict[str, Any]:
    registered = engine.get_plugin(plugin_id)
    if registered is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Plugin '{plugin_id}' not found",
        )
    return asdict(registered.manifest)


@app.post("/plugins/{plugin_id}/execute", tags=["plugins"])
def execute_plugin(plugin_id: str, payload: ExecutePluginRequest) -> dict[str, Any]:
    if engine.get_plugin(plugin_id) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Plugin '{plugin_id}' not found",
        )

    execution_id = str(uuid4())
    context = PluginContext(
        inputs=dict(payload.inputs),
        execution_id=execution_id,
        logger=logger,
    )
    result = engine.execute(plugin_id, context)
    return {
        "execution_id": execution_id,
        "plugin_id": plugin_id,
        "success": result.success,
        "message": result.message,
        "outputs": result.outputs,
        "metadata": result.metadata,
    }


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
