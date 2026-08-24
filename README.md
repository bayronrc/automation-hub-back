# Automation Hub Backend

Backend modular para cargar, registrar y ejecutar plugins de automatizacion.

## Documentacion

- [ARCHITECTURE.md](ARCHITECTURE.md)
- [PLUGINS.md](PLUGINS.md)
- [DEVELOPMENT.md](DEVELOPMENT.md)

## Estado actual

- El motor se compone de `PluginLoader`, `PluginRegistry` y `PluginRunner`.
- `main.py` funciona como un script de demostracion que instancia el motor y ejecuta el plugin `radicador_fomag`.
- Los modelos compartidos viven en `app/schemas/plugin.py`.
- El decorador `read_file` esta en `app/core/decorators.py` y expone el contenido del archivo dentro de `PluginContext.inputs`.

## Estructura principal

```text
app/
	core/
	plugins/
	schemas/
tests/
main.py
```

## Comandos utiles

```bash
python -m venv .venv
pip install -r requirements.txt
python -m unittest -v tests.test_plugin_engine
python main.py
```

## Notas

- El proyecto declara dependencias para FastAPI y Uvicorn, pero aun no expone una app HTTP en `main.py`.
- La carga de plugins depende de `manifest.json` con un `entrypoint` en formato `module:ClassName`.
