# Lab 2 - Automatizar y diagnosticar

## Preparación
1. Habilita **GitHub Actions** en el repositorio. 

2. Crea un **fine-grained PAT token** con permiso de cuenta **Copilot Requests** y acceso a Copilot CLI. 

3. Guarda el PAT token como `COPILOT_GITHUB_TOKEN` dentro de **GitHub Actions Repository Secret**. Nunca lo pegues en archivos ni logs. 

## 1. Fallo controlado

El workflow suministrado usa ejecución manual.

1. En GitHub ve a la pestaña `Actions`, da clic en `Evaluate agent` y presiona el botón `Run workflow`. 

Con `real_ai=false`, se ejecutan tests y un fixture deliberadamente incorrecto, que produce gate fallido. 

2. Abre el job y localiza el step marcado en rojo. 

3. Descarga `evaluation-evidence` en `Summary` > `Artifacts`. 

4. Inspecciona `report.json`: 

    * T1 es incorrecto
    * `success_rate=0.75`
    * `gate_threshold=1.0`
    * `gate_pass=false`
    
No hay llamadas IA en este modo. 

Un gate fallido no significa que falle la infraestructura. La causa raíz del fallo controlado es el resultado incorrecto del fixture, no un problema de autenticación ni de CI. ¿Qué evidencia permite distinguirlos?

Sigue el identificador de ejecución y encontremos la evidencia.

## 2. Evidencias
1. Abre los eventos de una ejecución real del lab 1. 

2. Busca `call.start` y `call.end` con el mismo `span_id`. 

3. Correlaciona caso, rol, duración, código de salida y check. 

4. Abre el prompt y respuesta con el mismo prefijo. 

5. Distingue un fallo funcional (etiqueta) de uno operacional (timeout, autenticación). 

6. Ejecuta de nuevo el workflow, pero selecciona `real_ai=true`.

Los artefactos se suben incluso si falla el gate. 

## 3. Logs de Copilot en VS Code

1. En Visual Studio Code, abre el menú `View`, elige `Output` y selecciona `GitHub Copilot / GitHub Copilot Chat` según como aparezca. 

2. En la paleta de comandos, busca `Developer: Open Extension Logs Folder`, `Developer: Set Log Level` y `Chat Diagnostics` si están disponibles. 

3. Activa temporalmente `Trace`

4. Envía el siguiente prompt: **Resume en una frase qué es la observabilidad** y revisa registros. 

5. Restaura Info. 

6. En versiones compatibles abre Agent Debug Panel. 

Los logs IDE no son los eventos de nuestro script CLI.

## 4. Sesión del Agente Cloud (GitHub Copilot Cloud Agent)

(Opcional, solo si tienes acceso a este agente. Consume varios AI credits).

1. Desde [github.com/copilot](https://github.com/copilot) inicia una tarea sobre el repositorio: 

```text
Añade documentación de las categorías de soporte en un archivo nuevo, sin cambiar las pruebas
```

2. No hagas merge. 

3. Abre el panel de agentes, selecciona la sesión y examina herramientas registradas, progreso, duración, uso de tokens si se muestra y validaciones. 

4. Si genera commits, sigue el enlace del commit a los session logs. 

