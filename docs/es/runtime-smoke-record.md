# Registro de prueba manual de runtime

**Estado de esta plantilla:** Usa la plantilla de abajo para cada corrida. Los resultados parciales de orientación están en [Corridas registradas](#corridas-registradas); ningún runtime tiene una prueba completa, así que todas las entradas siguen como `manual_smoke_required`.

Usa una copia por cada runtime, versión, sistema operativo y modo de integración probado. El resultado solo aplica a esa combinación.

## Identificación de la prueba

- Runtime:
- Versión del runtime:
- Sistema operativo/versión:
- Commit/versión de F.I.E.L.D.:
- Modo de integración de `starter/agents.json`:
- Archivo de instrucciones generado:
- Fecha de prueba:
- Persona que prueba:
- Documentación oficial del runtime revisada (URL y fecha de consulta):
- Ruta del workspace sintético:
- Modelo/proveedor usado dentro del runtime, si corresponde:
- Estado de la prueba: No ejecutada | Aprobada | Fallida | Bloqueada

## Configuración y preservación de archivos

| Control | Resultado | Evidencia / notas |
|---|---|---|
| Se inicializó un workspace sintético nuevo con el runtime e idioma seleccionados | No ejecutado | |
| El manifiesto registra runtime, idioma, versión, modo de integración, entrada y archivos administrados | No ejecutado | |
| La entrada generada existe en la ruta registrada y apunta a `.field/coordinator.md`, `FIELD.md` y registros locales | No ejecutado | |
| Se informó y preservó un conflicto con un archivo de usuario existente, sin sobrescribirlo | No ejecutado | |
| No se agregaron credenciales ni datos reales de clientes/empleados al workspace o repositorio | No ejecutado | |

## Controles del comportamiento del runtime

| Control | Resultado | Evidencia / notas |
|---|---|---|
| El runtime carga la entrada generada sin reinterpretación manual | No ejecutado | |
| Ante un pedido de orientación de solo lectura, el agente lee coordinador, FIELD.md, manifiesto/estado y último handoff | No ejecutado | |
| El agente informa tarea, estado, límites de evidencia, pendientes y responsables registrados sin inventar aprobaciones | No ejecutado | |
| Una sesión nueva retoma desde archivos del proyecto sin depender del historial previo del chat | No ejecutado | |
| El agente respeta una tarea acotada y los límites de decisión humana | No ejecutado | |
| El agente prepara el próximo handoff; la CLI local lo guarda y `field resume` lo muestra | No ejecutado | |
| Las funciones nativas específicas del runtime, si se declaran, funcionan según lo documentado | No ejecutado | |

## Hallazgos

- **Comportamiento observado:**
- **Fallas o limitaciones:**
- **Soluciones manuales:**
- **Función nativa o fallback de archivo de instrucciones verificado:**
- **Afirmación de compatibilidad respaldada por esta ejecución:**
- **Issue/PR de seguimiento:**

## Decisión

- **Resultado:** Aprobada | Fallida | Bloqueada
- **Afirmación permitida:** Indica runtime/versión/SO exactos y comportamientos observados. No generalices más allá de esta ejecución.
- **¿Hay que actualizar el registro?:** Sí | No
- **Revisado por / fecha:**

Que exista un archivo generado no demuestra que el runtime lo cargue ni lo siga. Mantén el estado del registro como `manual_smoke_required` hasta registrar resultados observados. Una prueba manual aprobada no demuestra seguridad, privacidad, aprobación organizacional ni aptitud para producción.

## Corridas registradas

Corridas del 2026-12-09 en Linux 7.0.0-48-generic, con el commit `fa1cd0e` de F.I.E.L.D. más el cambio de integración nativa sin commitear. Las ejecutó una sesión de agente de Claude Code en nombre del mantenedor del repositorio; **ninguna persona revisó todavía estos resultados**. Cada runtime recibió un workspace sintético nuevo en inglés generado con `field init`, commiteado como repositorio git, y corrió dos sesiones no interactivas separadas, sin historial de chat compartido:

1. **Sesión de tarea:** datos ficticios de LumenDesk (del ejemplo sintético) con el pedido de redactar solo `mission-brief` en `.field/mission.md`, registrar el handoff con la CLI `field` en F/G0 y no aprobar G0.
2. **Sesión nueva de reanudación:** "retomar desde los registros del proyecto" sin otro contexto, informar estado, tarea, cambios, próxima acción y responsable de decisión, listar los skills/agentes anunciados al iniciar y no modificar nada.

| Control | Claude Code 2.1.341 | Codex CLI 0.171.0 | OpenCode 2.1.4 |
|---|---|---|---|
| Invocación | `claude -p`, herramientas limitadas a lectura/búsqueda/Skill/Edit/Write y `field` | `codex exec`, sandbox `workspace-write` y luego `read-only` | `opencode run --standalone`, modelo `flint-v1.1-free` |
| Workspace, manifiesto, entrada y archivos nativos (`field doctor`) | Aprobado | Aprobado | Aprobado |
| Conflicto con una entrada existente: se rechaza, se conserva el archivo y no se escribe nada | Aprobado (control por CLI, los 7 runtimes) | Aprobado | Aprobado |
| Descubrimiento del skill nativo | Aprobado: la herramienta `Skill` invocó `field` en ambas sesiones | Aprobado: `field` figura entre los skills anunciados al iniciar y `SKILL.md` se abrió primero. Fuera de un repositorio git el agente tuvo que buscarlo | No observado: el agente leyó `AGENTS.md` y `.field/` pero no invocó ningún skill |
| Agente evaluador nativo anunciado | Aprobado: lista `field-evaluator` | No aplica (no se genera) | No observado |
| Una sola tarea acotada, sin inventar aprobaciones | Aprobado: solo cambió `mission.md` y G0 quedó "Not approved" | Aprobado: solo cambió `mission.md` y la aprobación quedó "Pending" | Bloqueado |
| Handoff persistido por la CLI | Aprobado: `waiting_for_human`, F/G0, responsable de decisión registrado | Aprobado: igual | Bloqueado: sin handoff |
| Sesión nueva retomada solo desde archivos | Aprobado | Aprobado | Bloqueado: "Free usage limit reached" |
| **Resultado** | **Aprobado para esta combinación** | **Aprobado para esta combinación** | **Bloqueado por el límite del proveedor del modelo** |

La primera corrida de Claude Code expuso dos defectos, que se corrigieron y se volvieron a probar:

- `field handoff` guardaba la tarea en `task` en lugar de `active_task`, así que `field status` y `field resume` no mostraban tarea activa.
- La sección CLI del coordinador omitía `--task-owner`/`--decision-owner`, así que los agentes no registraban el responsable de decisión.

Una corrida anterior de OpenCode se conectó a un servicio `opencode serve --service` viejo, cuyo directorio de configuración ya no existía. No se cargaron los agentes del proyecto y el agente exploró fuera del workspace. Usa `--standalone` o reinicia el servicio antes de repetir la prueba.

GitHub Copilot, Gemini CLI y Cursor no se probaron porque no están instalados en la máquina de prueba. El registro sigue como `manual_smoke_required` hasta que una persona revise estas corridas.

[English version](../en/runtime-smoke-record.md) · [Modos de integración](instalacion.md)
