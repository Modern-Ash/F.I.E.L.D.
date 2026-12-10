# Instalar el comando F.I.E.L.D.

<!-- language-link -->
[English](../en/installation.md)

## Instalar desde un checkout

Clona el repositorio y registra el comando `field`:

```sh
git clone https://github.com/Modern-Ash/F.I.E.L.D..git field
cd field
./scripts/install.sh
field init
```

El repositorio puede requerir acceso a GitHub. El instalador usa Python 3 y shell POSIX, crea un enlace simbólico en `~/.local/bin` y no sobrescribe un comando existente. Configura `FIELD_BIN_DIR` para elegir otro directorio. Si no se encuentra `field`, agrega ese directorio a `PATH`.

El asistente pregunta el directorio del proyecto, el idioma y el runtime antes de crear archivos. Conserva los archivos existentes y muestra los conflictos. No solicita credenciales del modelo ni llama APIs de modelos.

## Modos de integración por runtime

El registro [agents.json](../../starter/agents.json) documenta la entrada y el modo de integración que genera el inicializador. Estos modos describen los archivos generados; no certifican compatibilidad.

| Runtime | Entrada generada | Archivos nativos | Capacidad nativa | Referencias oficiales (verificadas 2026-12-09) |
| --- | --- | --- | --- | --- |
| Codex | `AGENTS.md` | `.agents/skills/field/SKILL.md` | Documentada | [Skills](https://learn.chatgpt.com/docs/build-skills), [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) |
| Claude Code | `CLAUDE.md` (importa `@.field/coordinator.md`) | `.claude/skills/field/SKILL.md`, `.claude/agents/field-evaluator.md` | Documentada | [Skills](https://code.claude.com/docs/en/skills), [Subagentes](https://code.claude.com/docs/en/sub-agents), [Memoria](https://code.claude.com/docs/en/memory) |
| OpenCode | `AGENTS.md` | `.opencode/skills/field/SKILL.md`, `.opencode/agents/field-evaluator.md` (`mode: subagent`) | Documentada | [Skills](https://opencode.ai/docs/skills), [Agentes](https://opencode.ai/docs/agents), [Reglas](https://opencode.ai/docs/rules) |
| Cursor | `.cursor/rules/field.mdc` | Ninguno | No evaluada (no se pudo leer la documentación oficial) | — |
| GitHub Copilot | `.github/copilot-instructions.md` | `.github/skills/field/SKILL.md`, `.github/agents/field-evaluator.agent.md` | Documentada | [Agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills), [Agentes personalizados](https://code.visualstudio.com/docs/copilot/customization/custom-agents) |
| Gemini CLI | `GEMINI.md` (importa `@.field/coordinator.md`) | `.gemini/skills/field/SKILL.md` | Documentada | [Skills](https://geminicli.com/docs/cli/skills/), [GEMINI.md](https://geminicli.com/docs/cli/gemini-md/) |
| Genérico / manual | `FIELD-AGENT-INSTRUCTIONS.md` | Ninguno | No corresponde | — |

`Documentada` significa que las rutas generadas siguen la documentación oficial vigente del proveedor; no es un resultado de prueba manual ni una certificación de compatibilidad. Cada skill usa los campos `name` y `description` en el frontmatter. En Copilot y Gemini CLI se verificó el directorio de skills, pero no se leyó la página del frontmatter; los campos siguen el formato común de Agent Skills. El agente evaluador se genera solo donde el runtime documenta agentes personalizados a nivel de proyecto.

Todas las integraciones siguen marcadas `manual_smoke_required`. Sigue el procedimiento manual de la [guía del starter](../../starter/README.es.md) y completa el [registro de prueba](runtime-smoke-record.md) antes de afirmar compatibilidad. `field init` instala archivos nativos solo para el runtime elegido; `field doctor` los lista, y quitar los archivos nativos de un workspace es decisión del responsable del proyecto.

## Actualización y desinstalación

Actualiza el checkout con `git pull --ff-only`; el enlace simbólico seguirá usando ese checkout. Ejecuta otra vez `./scripts/install.sh` para confirmar el lanzador. Para quitar el comando, usa `./scripts/uninstall.sh`; elimina solo el enlace simbólico y conserva el checkout y los workspaces generados.

El manifiesto registra la versión de F.I.E.L.D., runtime, idioma, modo de integración, archivo de entrada y lista de archivos generados. Ejecuta `field doctor RUTA` para consultar versión, entrada seleccionada, evaluación de capacidad nativa y archivos administrados faltantes.
