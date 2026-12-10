# Instalar el comando F.I.E.L.D.

<!-- language-link -->
[English](../en/installation.md)

## Instalar desde un checkout

Clona el repositorio y registra el comando `field`:

```sh
git clone https://github.com/Modern-Ash/field.git
cd field
./scripts/install.sh
field init
```

El repositorio puede requerir acceso a GitHub. El instalador usa Python 3 y shell POSIX, crea un enlace simbólico en `~/.local/bin` y no sobrescribe un comando existente. Configura `FIELD_BIN_DIR` para elegir otro directorio. Si no se encuentra `field`, agrega ese directorio a `PATH`.

El asistente pregunta el directorio del proyecto, el idioma y el runtime antes de crear archivos. Conserva los archivos existentes y muestra los conflictos. No solicita credenciales del modelo ni llama APIs de modelos.

## Modos de integración por runtime

El registro [agents.json](../../starter/agents.json) documenta la entrada y el modo de integración que genera el inicializador. Estos modos describen los archivos generados; no certifican compatibilidad.

| Runtime | Entrada generada | Modo | Evaluación de capacidad nativa |
| --- | --- | --- | --- |
| Codex | `AGENTS.md` | Integración mediante archivo de instrucciones | No evaluada |
| Claude Code | `CLAUDE.md` | Integración mediante archivo de instrucciones | No evaluada |
| OpenCode | `AGENTS.md` | Integración mediante archivo de instrucciones | No evaluada |
| Cursor | `.cursor/rules/field.mdc` | Regla de proyecto de Cursor | No evaluada |
| GitHub Copilot | `.github/copilot-instructions.md` | Instrucciones del repositorio | No evaluada |
| Gemini CLI | `GEMINI.md` | Integración mediante archivo de instrucciones | No evaluada |
| Genérico / manual | `FIELD-AGENT-INSTRUCTIONS.md` | Fallback manual | No corresponde |

Todas las integraciones listadas siguen marcadas `manual_smoke_required`; ninguna tiene compatibilidad certificada y todavía no se evaluaron las capacidades nativas de cada runtime. Sigue el procedimiento manual de la [guía del starter](../../starter/README.es.md) y completa el [registro de prueba](runtime-smoke-record.md) antes de hacer una afirmación.

## Actualización y desinstalación

Actualiza el checkout con `git pull --ff-only`; el enlace simbólico seguirá usando ese checkout. Ejecuta otra vez `./scripts/install.sh` para confirmar el lanzador. Para quitar el comando, usa `./scripts/uninstall.sh`; elimina solo el enlace simbólico y conserva el checkout y los workspaces generados.

El manifiesto registra la versión de F.I.E.L.D., runtime, idioma, modo de integración, archivo de entrada y lista de archivos generados. Ejecuta `field doctor RUTA` para consultar versión, entrada seleccionada, evaluación de capacidad nativa y archivos administrados faltantes.
