import logging
import tempfile
import unittest
from pathlib import Path

from app.core.loader import PluginLoader
from app.core.registry import PluginRegistry
from app.core.runner import PluginRunner
from app.schemas.plugin import PluginContext


class PluginEngineTests(unittest.TestCase):
    def test_loader_registry_and_runner_work_together(self) -> None:
        project_root = Path(__file__).resolve().parents[1]
        plugins_path = project_root / "app" / "plugins"

        loader = PluginLoader(plugins_path)
        registry = PluginRegistry()

        loaded = loader.load_all()
        for plugin in loaded:
            registry.register(plugin)

        self.assertTrue(registry.has_plugin("radicador_fomag"))
        manifests = registry.list_manifests()
        self.assertTrue(any(manifest.id == "radicador_fomag" for manifest in manifests))

        with tempfile.TemporaryDirectory() as tmpdir:
            file_path = Path(tmpdir) / "sample.txt"
            file_path.write_text("contenido de prueba", encoding="utf-8")

            context = PluginContext(
                inputs={"excel": str(file_path)},
                success=True,
                working_directory=Path(tmpdir),
                execution_id="exec-1",
                logger=logging.getLogger("test"),
            )

            runner = PluginRunner()
            result = runner.execute("radicador_fomag", context, registry)

            self.assertTrue(result.success)
            self.assertIn("contenido de prueba", result.outputs[0])


if __name__ == "__main__":
    unittest.main()
