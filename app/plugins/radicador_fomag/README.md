# Radicador FOMAG

Este plugin es un ejemplo inicial dentro de Automation Hub para demostrar cómo una automatización puede ser encapsulada como un módulo independiente.

## Contextualización del proyecto

Automation Hub está pensado como una plataforma modular de automatización para procesos empresariales. En lugar de tener scripts aislados y dispersos, el sistema centraliza la ejecución a través de un motor que puede descubrir, cargar y ejecutar plugins especializados.

En este contexto, el backend actúa como el motor de ejecución. Su responsabilidad no es implementar directamente cada automatización, sino proporcionar una estructura común para que cada plugin reciba entradas, ejecute lógica específica y devuelva resultados consistentes.

## ¿Qué hace este plugin?

El plugin Radicador FOMAG representa un caso de uso simple: recibir un archivo de entrada, leer su contenido y devolverlo como resultado del proceso.

## ¿Por qué este diseño?

- Permite separar la lógica de negocio del flujo general del sistema.
- Facilita la incorporación de nuevos plugins sin modificar el motor principal.
- Mantiene un contrato claro entre entrada, ejecución y salida.

## Flujo básico

1. El sistema recibe una entrada con la ruta del archivo.
2. El plugin lee el contenido mediante el decorador readFile.
3. El resultado se devuelve en un objeto de tipo PluginResult.

## Arquitectura relacionada

Este plugin forma parte de una arquitectura basada en:
- plugins independientes;
- contexto compartido de ejecución;
- resultados estandarizados;
- separación entre motor y automatizaciones.
