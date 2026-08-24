from app.core.decorators import read_file
from app.core.plugin import Plugin
from app.schemas.plugin import PluginContext, PluginResult


class RadicadorFomag(Plugin):
    @read_file("excel", output_name="excel_content") # type: ignore
    def execute(self, context: PluginContext) -> PluginResult:
        if context.logger is not None:
            context.logger.info("Leyendo archivo Excel...")

        archivo = context.inputs["excel"]
        contenido = context.inputs.get("excel_content", "")

        return PluginResult(
            success=True,
            message="PDF generado",
            outputs=[contenido],
        )
