import csv
import io

from app.core.decorators import read_file
from app.core.plugin import Plugin
from app.schemas.plugin import PluginContext, PluginResult


class CsvSummaryPlugin(Plugin):
    """Analyzes CSV content or files and returns structured summary metrics."""

    @read_file("csv_file", output_name="csv_text")  # type: ignore
    def execute(self, context: PluginContext) -> PluginResult:
        raw_csv = context.inputs.get("csv_text")
        if not raw_csv or not str(raw_csv).strip():
            return PluginResult(
                success=False,
                message="No CSV input provided",
                outputs=[],
            )

        reader = csv.DictReader(io.StringIO(str(raw_csv).strip()))
        headers = list(reader.fieldnames or [])
        rows = list(reader)
        row_count = len(rows)

        missing_by_col = {
            col: sum(1 for row in rows if row.get(col) is None or str(row.get(col)).strip() == "")
            for col in headers
        }
        summary_line = (
            f"rows={row_count}; columns={len(headers)}; headers={','.join(headers)}"
        )

        if context.logger is not None:
            context.logger.info("Analyzed CSV: %s", summary_line)

        return PluginResult(
            success=True,
            message=f"Analyzed {row_count} rows across {len(headers)} columns",
            outputs=[summary_line],
            metadata={
                "rows": row_count,
                "columns": headers,
                "missing_values": missing_by_col,
            },
        )
