# Instalar el comando F.I.E.L.D.

<!-- language-link -->
[English](../en/installation.md)

## Instalar la CLI en tu computadora

F.I.E.L.D. se instala como un producto de línea de comandos, separado del workspace que inicializa. La instalación recomendada usa [uv](https://docs.astral.sh/uv/) para crear un entorno aislado:

```sh
uv tool install "git+https://github.com/Modern-Ash/F.I.E.L.D..git"
field --help
```

Después inicializá un workspace nuevo o el directorio actual:

```sh
field init <ruta-del-workspace>
# o, desde el directorio del workspace:
field init .
```

El inicializador pregunta el idioma de la documentación y el runtime del agente. Escribe en el destino la guía de etapas, plantillas de artefactos y ceremonias, registros, manifiesto y la entrada de instrucciones y archivos nativos de skill/agente del runtime elegido. No instala skills para otros runtimes. La skill generada usa el comando `field` instalado para las operaciones locales de sesión.

```mermaid
flowchart TD
    A["Instalar la CLI F.I.E.L.D. en la computadora"] --> B["Ejecutar field init para un workspace"]
    B --> C["Elegir idioma y runtime del agente"]
    C --> D["Generar registros F.I.E.L.D. y archivos del runtime elegido"]
    D --> E["Abrir ese agente desde el workspace"]
```

| Instalado en la computadora | Generado en el workspace |
|---|---|
| La CLI `field` y sus comandos locales de sesión | Registros `FIELD.md`, `.field/`, contratos, plantillas y manifiesto |
| Inicializador F.I.E.L.D. versionado y paquete de recursos | Una entrada de instrucciones específica del runtime |
| Sin credenciales del modelo/proveedor | Skill nativa F.I.E.L.D. y agente evaluador solo cuando el runtime los soporta |

La elección del runtime se registra en `.field/manifest.json` y controla qué archivos de integración genera `init`. El agente lee los archivos del workspace; no instala otro runtime ni cambia el modelo configurado allí. Actualizar la CLI en la computadora no sobrescribe silenciosamente archivos de workspaces existentes.

La CLI requiere Python 3.10 o superior. No solicita credenciales del modelo ni llama APIs de modelos. Configurá el modelo y proveedor dentro del runtime elegido.

### Checkout para colaboradores

El script del repositorio `./scripts/install.sh` registra un enlace simbólico al checkout y está pensado para desarrollo local. El comando sigue usando ese checkout a medida que cambia. Para instalar el producto de forma independiente, usa `uv tool install`.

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

## Actualizar y desinstalar

Actualizá la CLI instalada con:

```sh
uv tool upgrade field-engagement-cli
```

Desinstalala con:

```sh
uv tool uninstall field-engagement-cli
```

Estas operaciones afectan la instalación de la CLI en tu computadora. No eliminan los workspaces generados. Cada workspace registra en `.field/manifest.json` la versión de F.I.E.L.D. que lo creó; revisá y actualizá sus archivos de forma deliberada al adoptar una versión más nueva.
