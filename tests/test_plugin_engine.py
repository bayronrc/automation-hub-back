import logging
import tempfile
import unittest
from pathlib import Path

from app.core.engine import AutomationEngine
from app.core.loader import PluginLoader
from app.core.plugin import Plugin
from app.core.registry import PluginRegistry
from app.core.runner import PluginRunner
from app.schemas.plugin import PluginContext, PluginManifest, PluginResult, RegisteredPlugin


class _FailingPlugin(Plugin):
    def execute(self, context: PluginContext) -> PluginResult:
        raise RuntimeError("boom")


class PluginEngineTests(unittest.TestCase):
    def setUp(self) -> None:
        project_root = Path(__file__).resolve().parents[1]
        self.plugins_path = project_root / "app" / "plugins"

    def test_loader_discovers_builtin_plugins_and_metadata(self) -> None:
        loader = PluginLoader(self.plugins_path)
        registry = PluginRegistry()

        for plugin in loader.load_all():
            registry.register(plugin)

        self.assertTrue(registry.has_plugin("radicador_fomag"))
        self.assertTrue(registry.has_plugin("csv_summary"))

        csv_plugin = registry.get("csv_summary")
        assert csv_plugin is not None
        self.assertEqual(csv_plugin.manifest.category, "Data")
        self.assertTrue(csv_plugin.manifest.description)

    def test_radicador_fomag_reads_file_via_decorator(self) -> None:
        engine = AutomationEngine(self.plugins_path)
        engine.initialize()

        with tempfile.TemporaryDirectory() as tmpdir:
            file_path = Path(tmpdir) / "sample.txt"
            file_path.write_text("contenido de prueba", encoding="utf-8")

            context = PluginContext(
                inputs={"excel": str(file_path)},
                working_directory=Path(tmpdir),
                execution_id="exec-1",
                logger=logging.getLogger("test"),
            )
            result = engine.execute("radicador_fomag", context)

            self.assertTrue(result.success)
            self.assertIn("contenido de prueba", result.outputs[0])

    def test_missing_file_is_captured_as_failed_result(self) -> None:
        engine = AutomationEngine(self.plugins_path)
        engine.initialize()

        context = PluginContext(inputs={"excel": "/nonexistent/missing.txt"})
        result = engine.execute("radicador_fomag", context)

        self.assertFalse(result.success)
        self.assertIn("El archivo no existe", result.message)

    def test_csv_summary_plugin_computes_metrics(self) -> None:
        engine = AutomationEngine(self.plugins_path)
        engine.initialize()

        context = PluginContext(
            inputs={"csv_text": "name,role,city\nAna,Backend,Pasto\nLuis,,Bogota\n"}
        )
        result = engine.execute("csv_summary", context)

        self.assertTrue(result.success)
        self.assertEqual(result.metadata["rows"], 2)
        self.assertEqual(result.metadata["columns"], ["name", "role", "city"])
        self.assertEqual(result.metadata["missing_values"], {"name": 0, "role": 1, "city": 0})

    def test_runner_handles_missing_plugin_and_exceptions(self) -> None:
        registry = PluginRegistry()
        registry.register(
            RegisteredPlugin(
                manifest=PluginManifest(id="failing", name="Failing"),
                instance=_FailingPlugin(),
                path=Path("."),
            )
        )
        runner = PluginRunner(registry)

        missing = runner.execute("does_not_exist", PluginContext())
        self.assertFalse(missing.success)
        self.assertIn("not found", missing.message)

        failed = runner.execute("failing", PluginContext())
        self.assertFalse(failed.success)
        self.assertEqual(failed.message, "boom")

    def test_engine_initialize_is_idempotent(self) -> None:
        engine = AutomationEngine(self.plugins_path)
        engine.initialize()
        count_first = len(engine.list_plugins())
        engine.initialize()
        count_second = len(engine.list_plugins())

        self.assertEqual(count_first, count_second)
        self.assertGreaterEqual(count_first, 2)


if __name__ == "__main__":
    unittest.main()
