
from ast import main
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from app.core.engine import AutomationEngine
from app.schemas.plugin import PluginContext


engine = AutomationEngine(
    Path("app/plugins")
)

engine.initialize()

context = PluginContext(
    inputs={
        "excel": "C:/temp/prueba.txt"
    },
    logger=None
)

result = engine.execute(
    "radicador_fomag",
    context
)

app = FastAPI(docs_url="/")



@app.get("/plugins")
def read_plugins():
    return engine.list_plugins()

if __name__ == "__main__":
    main()
