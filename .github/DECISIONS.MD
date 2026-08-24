# Architecture Decisions

Este documento registra las decisiones arquitectónicas tomadas durante el desarrollo de Automation Hub.

Su objetivo es explicar el razonamiento detrás de la arquitectura para facilitar el mantenimiento, la incorporación de nuevas funcionalidades y el trabajo colaborativo.

---

# ADR-001 - Automation Hub como plataforma

## Estado

Aceptado

## Contexto

Inicialmente el proyecto se planteó como un ejecutor de scripts de Python.

Durante el diseño se identificó que el objetivo real es centralizar automatizaciones reutilizables para distintos procesos empresariales, como:

- Procesamiento de archivos Excel.
- Generación de documentos.
- Integraciones con APIs.
- Automatización mediante Playwright o Selenium.
- Envío de RIPS.
- Procesos ETL.

## Decisión

Automation Hub se implementará como una plataforma de automatización basada en un Automation Engine extensible mediante plugins.

## Consecuencias

- Las automatizaciones estarán desacopladas del núcleo.
- Será posible agregar nuevas automatizaciones sin modificar el motor.
- El sistema será extensible.

---

# ADR-002 - Arquitectura basada en Plugins

## Estado

Aceptado

## Contexto

Cada automatización puede tener dependencias, configuraciones y lógica completamente diferentes.

No es conveniente centralizar toda la lógica dentro del backend.

## Decisión

Cada automatización será un Plugin independiente.

Cada plugin tendrá:

- manifest.json
- plugin.py

Opcionalmente podrá incluir:

- assets/
- README.md
- requirements.txt
- templates/

## Consecuencias

Cada plugin podrá evolucionar de forma independiente.

---

# ADR-003 - Uso de FastAPI

## Estado

Aceptado

## Contexto

El sistema necesita exponer una API para que el frontend pueda descubrir y ejecutar automatizaciones.

## Decisión

FastAPI será la capa HTTP del sistema.

FastAPI NO contendrá la lógica de negocio.

Toda la lógica estará dentro del Automation Engine.

## Consecuencias

El motor podrá reutilizarse desde:

- API REST
- CLI
- Scheduler
- Aplicaciones de escritorio
- Servicios futuros

---

# ADR-004 - Separación de responsabilidades

## Estado

Aceptado

## Decisión

Se adoptan los siguientes componentes principales.

PluginLoader

Responsable de:

- descubrir plugins
- leer manifests
- importar módulos

PluginRegistry

Responsable de:

- registrar plugins
- buscar plugins
- listar plugins

PluginRunner

Responsable de:

- ejecutar plugins
- controlar errores
- devolver PluginResult

Plugin

Responsable únicamente de implementar la lógica de negocio.

---

# ADR-005 - Manifest como fuente de verdad

## Estado

Aceptado

## Contexto

El sistema necesita conocer información sobre un plugin sin ejecutar código.

## Decisión

Toda la metadata vivirá en manifest.json.

Ejemplo:

- nombre
- versión
- autor
- categoría
- descripción
- entrypoint

## Consecuencias

El frontend podrá construir interfaces dinámicamente.

---

# ADR-006 - PluginContext

## Estado

Aceptado

## Contexto

Los plugins necesitan acceder a múltiples recursos.

## Decisión

Toda la información necesaria viajará dentro de PluginContext.

Ejemplo:

- inputs
- logger
- execution_id
- workspace
- settings

Los plugins no deben acceder a variables globales.

---

# ADR-007 - PluginResult

## Estado

Aceptado

## Contexto

Todos los plugins deben devolver resultados consistentes.

## Decisión

Todas las ejecuciones devolverán un PluginResult.

Ejemplo:

- success
- message
- outputs

Esto permite manejar correctamente errores y respuestas desde el frontend.

---

# ADR-008 - Descubrimiento automático

## Estado

Aceptado

## Decisión

Automation Hub descubrirá automáticamente los plugins presentes en:

app/plugins

No será necesario modificar código para agregar una nueva automatización.

Bastará con copiar una nueva carpeta.

---

# ADR-009 - Pathlib

## Estado

Aceptado

## Contexto

El proyecto debe ser compatible con distintos sistemas operativos.

## Decisión

Se utilizará pathlib en lugar de os.path.

## Consecuencias

- Código más legible.
- Compatibilidad multiplataforma.
- API moderna.

---

# ADR-010 - Futuro del proyecto

## Estado

Propuesto

Automation Hub evolucionará para incluir:

- Historial de ejecuciones.
- Scheduler.
- Sistema de usuarios.
- Configuración persistente.
- Integración con PostgreSQL.
- Cola de tareas.
- Plugins remotos.
- Aplicación de escritorio mediante Tauri.
