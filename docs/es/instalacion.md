# Instalar el comando F.I.E.L.D.

<!-- language-link -->
[English](../en/installation.md)

## Instalar la CLI en tu computadora

F.I.E.L.D. se instala como un producto de línea de comandos, separado del workspace que inicializa. La instalación recomendada usa [uv](https://docs.astral.sh/uv/) para crear un entorno aislado:

```sh
uv tool install field-engagement-cli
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

### Instalar desde PyPI (recomendado)

El paquete `field-engagement-cli` instala el comando `field`. Para fijar una release publicada específica, indicá su versión, por ejemplo `uv tool install "field-engagement-cli==0.2.1"`.

Para probar cambios todavía no publicados de la rama principal del repositorio público, usá:

```sh
uv tool install "git+https://github.com/Modern-Ash/F.I.E.L.D..git"
```

### Checkout para colaboradores

El script del repositorio `./scripts/install.sh` registra un enlace simbólico al checkout y está pensado para desarrollo local. El comando sigue usando ese checkout a medida que cambia. Para instalar el producto de forma independiente, usa `uv tool install`.

## Modos de integración por runtime

El registro [agents.json](../../starter/agents.json) documenta la entrada y el modo de integración que genera el inicializador. Estos modos describen los archivos generados; no certifican compatibilidad.

| Runtime | Entrada generada | Archivos nativos | Capacidad nativa | Referencias oficiales (verificadas 2026-12-09; Copilot, Gemini CLI y Cursor revisados de nuevo el 2026-12-10) |
| --- | --- | --- | --- | --- |
| Codex | `AGENTS.md` | `.agents/skills/field/SKILL.md` | Documentada | [Skills](https://learn.chatgpt.com/docs/build-skills), [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) |
| Claude Code | `CLAUDE.md` (importa `@.field/coordinator.md`) | `.claude/skills/field/SKILL.md`, `.claude/agents/field-evaluator.md` | Documentada | [Skills](https://code.claude.com/docs/en/skills), [Subagentes](https://code.claude.com/docs/en/sub-agents), [Memoria](https://code.claude.com/docs/en/memory) |
| OpenCode | `AGENTS.md` | `.opencode/skills/field/SKILL.md`, `.opencode/agents/field-evaluator.md` (`mode: subagent`) | Documentada | [Skills](https://opencode.ai/docs/skills), [Agentes](https://opencode.ai/docs/agents), [Reglas](https://opencode.ai/docs/rules) |
| Cursor | `.cursor/rules/field.mdc` | Ninguno | No evaluada: el 2026-12-10 las páginas oficiales de cursor.com redirigían a otro host, así que no se pudo verificar documentación vigente de Cursor | — |
| GitHub Copilot | `.github/copilot-instructions.md` | `.github/skills/field/SKILL.md`, `.github/agents/field-evaluator.agent.md` | Documentada | [Agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills), [Agentes personalizados](https://code.visualstudio.com/docs/copilot/customization/custom-agents) |
| Gemini CLI | `GEMINI.md` (importa `@.field/coordinator.md`) | `.gemini/skills/field/SKILL.md`, `.gemini/agents/field-evaluator.md` | Documentada | [Skills](https://geminicli.com/docs/cli/skills/), [Subagentes](https://geminicli.com/docs/core/subagents/), [GEMINI.md](https://geminicli.com/docs/cli/gemini-md/) |
| Genérico / manual | `FIELD-AGENT-INSTRUCTIONS.md` | Ninguno | No corresponde | — |

`Documentada` significa que las rutas generadas siguen la documentación oficial vigente del proveedor; no es un resultado de prueba manual ni una certificación de compatibilidad. Cada skill usa los campos `name` y `description` en el frontmatter. El 2026-12-10 se leyeron las páginas de creación de skills de Copilot y Gemini CLI: ambas usan `name` y `description`, y Copilot exige un `name` en minúsculas con guiones. Gemini CLI documenta subagentes de proyecto en `.gemini/agents/*.md` con `name` y `description` obligatorios, por eso su agente evaluador define `name: field-evaluator`. El sitio de Gemini CLI indica que Antigravity CLI reemplazó a Gemini CLI el 2026-06-18; Antigravity CLI no es un runtime registrado. El agente evaluador se genera solo donde el runtime documenta agentes personalizados a nivel de proyecto.

Los runtimes con skills nativas también reciben una skill por cada procedimiento de etapa y `field-gate` junto a la skill `field`. Cada una solo apunta a su procedimiento en `.field/commands/`, que existe en todos los workspaces, así que Cursor y el fallback genérico llegan a él mediante el coordinador. La ronda 3 del [registro de prueba](runtime-smoke-record.md) cubre `field-frame` y `field-gate` tal como se publicaron en v0.2.0; el mantenedor aceptó sus resultados y limitaciones el 2026-12-12. Sus cambios posteriores, y `field-investigate`, `field-engineer`, `field-launch` y `field-deliver`, no tienen prueba manual.

Claude Code, Codex, OpenCode y GitHub Copilot están marcados `smoke_reviewed`: el mantenedor revisó los resultados de prueba registrados para las versiones específicas del [registro de prueba](runtime-smoke-record.md). No es una certificación general de compatibilidad. Gemini CLI, Cursor (fuera del alcance del issue #11) y el fallback genérico siguen como `manual_smoke_required`. Sigue el procedimiento manual de la [guía del starter](../../starter/README.es.md) y completa el [registro de prueba](runtime-smoke-record.md) antes de afirmar compatibilidad. `field init` instala archivos nativos solo para el runtime elegido; `field doctor` los lista, y quitar los archivos nativos de un workspace es decisión del responsable del proyecto.

## Actualizar y desinstalar

Para actualizar una instalación desde PyPI a la última release, ejecutá:

```sh
uv tool upgrade field-engagement-cli
```

Si instalaste desde un tag de GitHub, indicá el tag nuevo al instalar. Reemplazá `X.Y.Z` por la versión que quieras:

```sh
uv tool install "git+https://github.com/Modern-Ash/F.I.E.L.D..git@vX.Y.Z"
```

Desinstalala con:

```sh
uv tool uninstall field-engagement-cli
```

Estas operaciones afectan la instalación de la CLI en tu computadora. No eliminan los workspaces generados. Cada workspace registra en `.field/manifest.json` la versión de F.I.E.L.D. que lo creó; usá `field upgrade` para renovar sus archivos del engine.

### Desplegar en un proyecto existente

`field init` puede ejecutarse sin preguntas, por ejemplo en un script:

```sh
field init . --runtime claude-code --lang es --name "Mi engagement"
```

Si el proyecto ya tiene el archivo de instrucciones compartido del runtime (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md` o `.github/copilot-instructions.md`), F.I.E.L.D. agrega un bloque entre `<!-- FIELD:START -->` y `<!-- FIELD:END -->` y deja el resto sin cambios. Cualquier otro archivo destino existente sigue siendo un conflicto y no se escribe nada.

### Actualizar un workspace

Actualizar la CLI no cambia los workspaces. Dentro de cada uno, ejecutá:

```sh
field upgrade --dry-run
field upgrade
```

| Se renueva | Nunca se toca |
|---|---|
| Coordinador, evaluador, procedimientos guiados, plantillas, contratos, archivos nativos de skills y agentes, los `README.md` dentro de `.field/` y el bloque marcado del archivo de instrucciones | Artefactos, `FIELD.md`, misión, decisiones, evidencia, handoffs, confirmaciones y estado de sesión |

Si un archivo del engine fue editado, o no se conoce su origen porque lo creó la v0.1.0, la versión anterior se copia a `.field/backups/` antes de reemplazarla. Desde ahí podés volver a aplicar tus cambios. El comando se detiene sin modificar nada si un archivo nuevo del engine reemplazaría uno que F.I.E.L.D. no creó, o si el workspace fue creado por una versión más nueva que la CLI.

## Versiones

`field --version` muestra la versión instalada. `starter/version.json` es la única fuente de versión: la leen los metadatos del paquete, `field --version` y el `.field/manifest.json` de cada workspace, y `field validate` rechaza una versión que no sea una release PEP 440. Una etiqueta de release es `v` más esa versión, por ejemplo `v0.1.0`. Las builds de desarrollo entre releases llevan el sufijo `.devN`, por ejemplo `0.2.0.dev0`.

## Integración continua y releases

Cada pull request y cada push a `main` ejecuta [`validate.yml`](../../.github/workflows/validate.yml) en Ubuntu y macOS con Python 3.10 y 3.14, la versión más antigua y la más nueva que admite `requires-python`. Ejecuta `field validate` y las pruebas unitarias, construye las distribuciones fuente y wheel, y ejecuta [`scripts/package-smoke.sh`](../../scripts/package-smoke.sh), que instala cada distribución en un entorno virtual limpio y prueba `field --help`, `field --version`, `field init` y `field doctor`. Cualquier falla hace fallar el check. Windows no se prueba.

Para publicar una release, fijá la versión en `starter/version.json`, mergeala a `main` y después empujá la etiqueta correspondiente:

```sh
git tag vX.Y.Z
git push origin vX.Y.Z
```

[`release.yml`](../../.github/workflows/release.yml) vuelve a ejecutar los checks, rechaza una etiqueta que no coincida con `starter/version.json`, construye y prueba las distribuciones, y crea una release de GitHub con el sdist, el wheel, un archivo `SHA256SUMS` y notas generadas. No necesita tokens de PyPI. Las releases de GitHub siempre se crean después de validar. La publicación en PyPI es opcional y protegida: el workflow publica en TestPyPI, instala y prueba esa versión, y luego espera la aprobación en el entorno GitHub `pypi` antes de publicar en PyPI las mismas distribuciones ya probadas. Si faltan las variables requeridas del repositorio, se omiten los jobs de PyPI.

### Configuración de publicación en PyPI

El nombre del paquete es `field-engagement-cli`; el comando instalado sigue siendo `field`. Este repositorio publicó la versión 0.2.1 en PyPI. Los pasos siguientes sirven para que quienes mantienen el proyecto configuren el workflow en otro repositorio o revisen la configuración de releases de este repositorio.

1. En **PyPI y TestPyPI**, agrega un Trusted Publisher de GitHub Actions para el proyecto `field-engagement-cli`, propietario `Modern-Ash`, repositorio `F.I.E.L.D.`, workflow `release.yml` y entorno `testpypi` o `pypi`. PyPI puede crear un proyecto nuevo cuando se usa por primera vez su publisher pendiente.
2. En la configuración del repositorio de GitHub, crea los entornos `testpypi` y `pypi`. Exige aprobación de un mantenedor para el entorno `pypi` y limita las ramas/tags que pueden desplegar según la política de releases.
3. En **Settings → Secrets and variables → Actions → Variables**, agrega `TEST_PYPI_PUBLISH_ENABLED=true` y `PYPI_PUBLISH_ENABLED=true`. Son variables del repositorio, no secretos. Ambas deben estar en `true` para publicar en producción.
4. Prepara una versión nueva en `starter/version.json`, actualiza ambos changelogs y los ejemplos de instalación, mergeala y envía el tag correspondiente `v<version>`. Las releases creadas antes del workflow de publicación no se publican retroactivamente.
5. Revisa los jobs de publicación e instalación de prueba en TestPyPI. Después, el job `pypi` espera la aprobación del entorno protegido; aprobalo solo cuando el resultado de TestPyPI y la release estén listos.

El workflow usa credenciales OIDC de corta duración mediante [PyPI Trusted Publishing](https://docs.pypi.org/trusted-publishers/); no guarda un API token permanente de PyPI. TestPyPI y PyPI requieren registros de publisher separados. Consulta la [guía de PyPA para publicar con GitHub Actions](https://packaging.python.org/en/latest/guides/publishing-package-distribution-releases-using-github-actions-ci-cd-workflows/).
