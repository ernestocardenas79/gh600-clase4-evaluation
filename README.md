# GH-600 - Clase 4 — Evaluación y optimización de agentes

Escenario: clasificación de tickets de soporte. 

## Requisitos previos

1. Instala Python 3.11+, Git, VS Code con GitHub Copilot, Node.js 24 y GitHub CLI actualizado. Necesitas acceso a Copilot CLI y, para el ejercicio opcional de GitHub Copilot Cloud Agent, acceso a esa función.

2. Clona el repositorio localmente y ábrelo en VS Code. Ejecuta `python -m venv .venv`. Activa con `source .venv/bin/activate` (macOS/Linux) o `.venv\Scripts\Activate.ps1` (PowerShell).

3. Ejecuta los siguientes comandos si no tienes instalada la CLI de GitHub Copilot: 

```bash
npm install -g @github/copilot
copilot --version
copilot login
gh auth login
```

Comprueba `copilot -p "Responde OK" -s --no-ask-user --model auto`. 

4. Instala la skill oficial de `agentic-aval` con el comando: `gh skills install github/awesome-copilot agentic-eval`. Selecciona el agente de destino `GitHub Copilot` y alcance de proyecto (`project`) si se solicita. 

5. Inspecciona `.agents/skills/agentic-eval/SKILL.md` antes de confiar en la carpeta. Reinicia el cliente si no detecta la skill.

6. Ejecuta `python -m unittest discover -s tests -v`. Deben pasar cinco tests.

7. Publica el repo: 

```bash
git init -b main
git add .
git commit -m "GH600 clase 4"
gh repo create gh600-clase4 --private --source=. --remote=origin --push
```

Si ya existe un repo, usa el remoto apropiado.

8. Prepara GitHub Actions y, si está disponible, una sesión cloud (ver lab 2).

## Ejecución

| Lab | Comando principal | Evidencia |
|---|---|---|
| 1 | `python demo.py evaluate` | 4 resultados + 4 jueces |
| 2 | `python demo.py fixture --gate 1 --fail-on-gate` | Fallo intencional de CI, JSONL y report |
| 3 | `python demo.py optimize --no-judge` | 2 casos de desarrollo + feedback, optimizador y 8 resultados de test |

`--model MODELO` permite fijar un modelo disponible en tu cuenta. Registra la versión de CLI y modelo antes de comparar. Sin este parámetro el modelo se selecciona automáticamente. El juez usa el mismo modelo seleccionado pero en una invocación separada. No equivale a evaluación humana independiente. Cada invocación tiene timeout de 120 segundos. 

## Artefactos

Cada ejecución crea `runs/<run_id>/`: `events.jsonl` (eventos correlacionados con span_id), prompts y respuestas numerados, `partial.json`, `report.json` y, al optimizar, `instructions.json`. 

Los eventos son instrumentación propia de Python. La latencia mide cada proceso Copilot, incluyendo arranque. El número de llamadas corresponde a invocaciones CLI, no a llamadas a herramientas o tokens. Los datos y respuestas pueden quedar registrados: no introduzcas secretos. El directorio runs no se sube a Git. Los artefactos CI tienen retención de siete días.

## Guías
- [Lab 1](labs/01-evaluacion.md)
- [Lab 2](labs/02-observabilidad.md)
- [Lab 3](labs/03-optimizacion.md)

## Fuentes
- https://awesome-copilot.github.com/skill/agentic-eval/
- https://docs.github.com/en/copilot/how-tos/troubleshoot-copilot/view-logs
- https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/manage-and-track-agents
- https://docs.github.com/en/copilot/how-tos/copilot-cli/automate-copilot-cli/run-cli-programmatically
- https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-programmatic-reference
- https://docs.github.com/en/copilot/how-tos/copilot-cli/automate-copilot-cli/automate-with-actions
- https://learn.microsoft.com/en-us/training/modules/memory-state-evaluation/

## Validación
Cinco tests unitarios locales exitosos. Fixture: 3/4 aciertos, esquema 4/4, gate 100% rechazado con código de salida 1. 

## Limpieza
Revocar PAT creado para la práctica, borrar runs locales y artefactos si contienen datos, eliminar repo solo si ya no se necesita.
