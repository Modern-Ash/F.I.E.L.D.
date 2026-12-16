# F.I.E.L.D.

[![Validate F.I.E.L.D.](https://github.com/Modern-Ash/F.I.E.L.D./actions/workflows/validate.yml/badge.svg)](https://github.com/Modern-Ash/F.I.E.L.D./actions/workflows/validate.yml) [![Licencia: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
<p align="center">
  <img src="https://raw.githubusercontent.com/Modern-Ash/F.I.E.L.D./main/assets/branding/field-logo.png" width="76" alt="F.I.E.L.D. logo: five connected workflow nodes" />
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/Modern-Ash/F.I.E.L.D./main/assets/branding/field-banner.jpg" alt="F.I.E.L.D. workflow across Frame, Investigate, Engineer, Launch, and Deliver, with a human decision gate before delivery" width="100%" />
</p>

**Forward-deployed Implementation, Engineering, Learning & Delivery**

Un harness por etapas para llevar una oportunidad de IA desde un problema operativo real hasta un workflow probado, respaldado por evidencia y con responsables humanos identificados.

F.I.E.L.D. incluye una CLI, instrucciones de proyecto y archivos de agente por runtime, registros durables del engagement, plantillas de artefactos, handoffs y validación local. El agente elegido trabaja las etapas junto con el usuario; la CLI conserva el estado del proyecto en archivos.

Este repositorio es el **engine**. Instalás su CLI una vez y lo desplegás en tu propio proyecto o workspace con `field init`; vos y tu agente trabajan ahí, no en este repositorio.

## Atlas de documentación

Navegá las etapas, los artefactos, los handoffs, las decisiones y las guías en el [portal HTML bilingüe](docs/index.html). Descargá el archivo y abrilo en el navegador, o publicalo con GitHub Pages. GitHub muestra el código HTML en su visor. Consultá la [guía del portal](docs/site/README.md).

## Las cinco etapas

| Etapa | Nombre | Resultado principal | Gate |
|---|---|---|---|
| **1 de 5 · F** | Frame the mission / Enmarcar la misión | Elegir prioridad, resultado, responsable y pregunta de evidencia | **G0 · Encaje de misión** |
| **2 de 5 · I** | Investigate the work / Investigar el trabajo | Mapear workflow real, línea base, evidencia y restricciones | **G1 · Suficiencia de realidad** |
| **3 de 5 · E** | Engineer the intervention / Diseñar la intervención | Definir límites IA/personas, salvaguardas, requisitos y pruebas | **G2 · Listo para construir** |
| **4 de 5 · L** | Launch a bounded loop / Lanzar un ciclo acotado | Ejecutar una prueba autorizada, apoyar usuarios y evaluar evidencia | **G3 · Decisión del piloto** |
| **5 de 5 · D** | Deliver, operate and learn / Entregar, operar y aprender | Transferir a un responsable operativo que acepte y mantenga el workflow | **G4 · Aceptación operativa** |

```mermaid
flowchart LR
    F["1/5 · F — Enmarcar"] --> I["2/5 · I — Investigar"]
    I --> E["3/5 · E — Diseñar"]
    E --> L["4/5 · L — Lanzar"]
    L --> D["5/5 · D — Entregar"]
```

Este es el recorrido predeterminado, no una cascada obligatoria. Se puede volver a una etapa si cambia la evidencia. Cada gate es una decisión humana, no una aprobación automática. Consulta el [método por etapas](docs/es/method.md) y el [playbook operativo detallado](docs/es/guides/playbook-fin-a-fin.md).

## Inicio rápido

Necesitás [uv](https://docs.astral.sh/uv/) y Python 3.10 o superior. Instalá la CLI publicada en PyPI y después creá un workspace:

```sh
uv tool install field-engagement-cli
field --version
field init mi-engagement
cd mi-engagement
field doctor
```

`field init` hace tres preguntas: idioma de la documentación, runtime del agente y nombre del engagement. Para usar el directorio actual, ejecutá `field init .`. Para probar cambios todavía no publicados de la rama principal del repositorio público, instalá con `uv tool install "git+https://github.com/Modern-Ash/F.I.E.L.D..git"`. La [página de releases](https://github.com/Modern-Ash/F.I.E.L.D./releases) también ofrece wheels y distribuciones fuente.

Después abrí el agente elegido en el workspace y pedile `field-frame` con lo que sabés del problema (en Claude Code, `/field-frame`). El agente pregunta por las brechas esenciales, redacta el mission brief y registra un handoff para tu revisión. **Siguiente paso: [tu primer engagement, paso a paso](docs/es/guides/primer-engagement.md).**

## Qué crea `field init`

| Ruta | Qué contiene |
|---|---|
| `FIELD.md` | Resumen del engagement que el agente y las personas leen primero |
| `.field/coordinator.md`, `.field/evaluator.md` | Protocolos del agente de trabajo y del evaluador independiente |
| `.field/artifacts/` | Tus artefactos de trabajo, con el ID del contrato como nombre, por ejemplo `.field/artifacts/mission-brief.md` |
| `.field/templates/` | Plantillas fuente localizadas; una plantilla no es un artefacto completo |
| `.field/session.json`, `.field/session-handoff.md` | Estado durable de la sesión e historial legible de handoffs |
| `.field/mission.md`, `.field/decisions.md`, `.field/evidence.md` | Registros del engagement |
| `.field/commands/` | Procedimientos guiados: uno por etapa y `field-gate` |
| `.field/contracts/`, `.field/manifest.json` | Contratos de etapas, artefactos y criterios; idioma, runtime, versión y archivos gestionados |
| Archivos del runtime, como `CLAUDE.md` y `.claude/skills/field/SKILL.md` | Solo la entrada y los archivos nativos de skill/agente del runtime elegido |

Todo son archivos locales del workspace; versionalos en tu propio repositorio si querés historial. `field init` nunca sobrescribe: si algún archivo destino existe, lista los conflictos y no escribe nada. Desde v0.2.0, un `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` o `.github/copilot-instructions.md` existente no es un conflicto: tu contenido queda igual y F.I.E.L.D. agrega su propio bloque marcado. Consultá el [flujo de artefactos](docs/es/flujo-artefactos.md) para ver cómo se conectan.

## Trabajar un engagement

Cada sesión sigue el mismo ciclo: el agente lee el coordinador y los registros de `.field/`, trabaja en una tarea acotada, escribe o actualiza artefactos y registra un handoff. Vos revisás el resultado. En cada gate (G0 a G4) una persona identificada decide si continuar, volver atrás o detenerse; el agente registra `waiting_for_human` y no aprueba su propio trabajo.

Estos son los comandos principales; la [referencia de la CLI](docs/es/referencia-cli.md) detalla todas las opciones, los archivos que escribe cada comando y los códigos de salida.

| Comando | Para qué sirve |
|---|---|
| `field init [ruta]` | Crear un workspace |
| `field upgrade [ruta]` | Llevar skills, procedimientos y plantillas nuevas a un workspace existente |
| `field status [ruta]` | Ver etapa, gate, estado, responsables y próxima acción |
| `field resume [ruta]` | Empezar una sesión nueva: estado, contexto del engagement y último handoff |
| `field handoff [ruta] --next-action "..."` | Registrar lo hecho y lo que sigue (`--task`, `--stage`, `--status`, `--artifact`, `--evidence`, `--decision`, `--blocker` y más; ver `field handoff --help`) |
| `field artifact ID [ruta]` | Crear un artefacto desde su plantilla, por ejemplo `mission-brief` |
| `field check [ruta]` | Listar artefactos faltantes o sin completar de la etapa activa |
| `field confirm ID [ruta] --by "..."` | Registrar que una persona confirmó un artefacto o recibió el último `handoff` |
| `field skip ID [ruta] --by "..." --reason "..."` | Registrar que una persona acordó no escribir un artefacto, para que no figure como faltante |
| `field gate G0 [ruta] --decision go --owner "..." --rationale "..."` | Registrar la decisión de una persona identificada: `go`, `revise` o `stop` |
| `field evaluate paquete.json` | Registrar una evaluación independiente de un paquete de evidencia; nunca aprueba |
| `field doctor [ruta]` | Revisar versión, runtime y que los archivos gestionados existan |
| `field validate` | Validar contratos, documentación y metadatos de este repositorio (colaboradores) |

Cada etapa tiene un procedimiento guiado: pedile a tu agente `field-frame`, `field-investigate`, `field-engineer`, `field-launch` o `field-deliver`, y `field-gate` para revisar un gate con su responsable (en Claude Code, `/field-frame` y así). Se probaron con cuatro runtimes en la ronda 4 del [registro de prueba](docs/es/runtime-smoke-record.md), pendiente de revisión del mantenedor. Para un trabajo chico, de bajo riesgo y de una sola persona, pedí el recorrido liviano: un artefacto por etapa.

Para retomar más tarde, en una sesión nueva del agente o con otra persona, ejecutá `field resume` y seguí desde la próxima acción registrada. Consultá el [método por etapas](docs/es/method.md), la [guía de gobernanza y handoffs](docs/es/guides/gobernanza.md) y la [guía de evaluación](docs/es/evaluacion.md).

## Runtimes soportados

| Runtime | Skill/agente nativo | Estado de smoke test |
|---|---|---|
| Claude Code, Codex, OpenCode, GitHub Copilot | Documentado | `smoke_reviewed` para las versiones del registro |
| Gemini CLI | Documentado | `manual_smoke_required`: no ejecutado |
| Cursor | No evaluado (solo regla de proyecto) | `manual_smoke_required`: fuera de alcance |
| Generic / manual | No aplica | `manual_smoke_required` |

`smoke_reviewed` significa que el mantenedor revisó resultados registrados para versiones específicas del runtime; no es una certificación de compatibilidad. Consultá el [registro de pruebas](docs/es/runtime-smoke-record.md) y la [guía de instalación](docs/es/instalacion.md#modos-de-integración-por-runtime). F.I.E.L.D. no elige ni configura el modelo dentro del runtime.

## Actualizar y desinstalar

```sh
uv tool upgrade field-engagement-cli
uv tool uninstall field-engagement-cli
```

`uv tool upgrade field-engagement-cli` instala la última release de PyPI. Si instalaste desde un tag de GitHub, volvé a instalar indicando el tag nuevo. Ninguno de estos comandos modifica los workspaces existentes. Después de actualizar la CLI, ejecutá `field upgrade --dry-run` y luego `field upgrade` dentro de un workspace para renovar sus archivos del engine; no se tocan artefactos, decisiones, evidencia ni estado de sesión. Cada workspace registra en `.field/manifest.json` la versión que lo creó. Consultá [versiones, CI y releases](docs/es/instalacion.md#versiones).

## Solución de problemas

| Problema | Qué hacer |
|---|---|
| Falla la instalación desde un fork privado o un repositorio fuente con `Repository not found` | Confirmá que tu cuenta tenga acceso y que Git esté autenticado, por ejemplo con `gh auth login` y `gh auth setup-git`. El paquete publicado en PyPI no requiere acceso a GitHub |
| `field: command not found` después de instalar | Ejecutá `uv tool update-shell` y abrí una terminal nueva |
| `field init` lista archivos y no escribe nada | Esos archivos ya existen. Elegí un directorio vacío o mové los archivos listados |
| `field doctor` informa archivos faltantes | Ejecutá `field upgrade`: vuelve a crear los archivos del engine que faltan. Restaurá los registros del engagement, como `.field/mission.md`, desde el control de versiones |
| El agente no menciona F.I.E.L.D. | Inicialo desde el directorio del workspace, revisá `field doctor` y pedile que lea `.field/coordinator.md` |
| `Unsupported session schema version` | El workspace usa otro formato de sesión. Instalá la versión de la CLI registrada en `.field/manifest.json` |

## Qué hace el harness

- Crea un workspace localizado con instrucciones, plantillas, contratos, manifiesto y registros de sesión.
- Permite elegir una integración de runtime y genera archivos nativos documentados cuando están soportados.
- Conserva estado, decisiones, evidencia y handoffs en .field para retomar en una sesión nueva.
- Ofrece los comandos locales listados en [Trabajar un engagement](#trabajar-un-engagement).

## Qué no hace

- No elige ni configura el modelo/proveedor dentro del runtime seleccionado. Eso se configura en el agente elegido.
- No llama APIs de modelos, guarda credenciales, toma decisiones organizacionales ni aprueba artefactos.
- No completa automáticamente las cinco etapas. El usuario y el agente trabajan la tarea solicitada y revisan cada handoff.
- Un workspace generado completo o un smoke test aprobado no autorizan uso de datos, operación productiva ni aprobación organizacional.

## Explorar el proyecto

- [Panel de workflows y diagramas para Miro](docs/diagrams/README.es.md)

- [Tu primer engagement, paso a paso](docs/es/guides/primer-engagement.md)
- [Referencia de la CLI](docs/es/referencia-cli.md)
- [Método: etapas y gates](docs/es/method.md)
- [Playbook detallado: entradas, pasos, resultados, roles y handoffs](docs/es/guides/playbook-fin-a-fin.md)
- [Flujo de artefactos](docs/es/flujo-artefactos.md)
- [Plantillas de artefactos](templates/es/index.md)
- [Gobernanza y handoffs](docs/es/guides/gobernanza.md)
- [Planificación de adopción](docs/es/guides/adopcion.md)
- [Diseño y pruebas del workflow](docs/es/guides/diseno-entrega.md)
- [Arquitectura del harness](docs/es/harness.md)
- [Referencias de diseño](docs/es/references.md)
- [Ejemplo sintético de principio a fin](examples/synthetic-engagement/README.es.md)
- [Registro de cambios](CHANGELOG.es.md) · [Contribuir](CONTRIBUTING.es.md) · [Política de seguridad](SECURITY.es.md)

## Estado actual

La CLI y la generación del workspace están implementadas y se prueban en CI. Los contratos de etapas y artefactos siguen propuestos. El estado de cada runtime figura en [Runtimes soportados](#runtimes-soportados). La versión actual está en el [registro de cambios](CHANGELOG.es.md).

F.I.E.L.D. es independiente y no está afiliado ni cuenta con el respaldo de sus referencias de diseño.

## Licencia

F.I.E.L.D. se publica bajo la [licencia MIT](LICENSE). El curso OpenAI Academy AI Leadership es solo una fuente metodológica: su texto no se redistribuye aquí (ver [referencias de diseño](docs/es/references.md)).

El inglés es canónico. [Ver resumen en inglés](README.md) o la [documentación completa en español](docs/es/README.md).
