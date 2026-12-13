# Registro de prueba manual de runtime

**Estado de esta plantilla:** Usa la plantilla de abajo para cada corrida. Los resultados ejecutados por un agente para Claude Code, Codex, OpenCode y GitHub Copilot CLI están en [Corridas registradas](#corridas-registradas). El mantenedor revisó y aceptó las rondas 1 y 2 el 2026-12-10 y la ronda 3 el 2026-12-12, así que esas cuatro entradas del registro están como `smoke_reviewed`; Gemini CLI, Cursor y el fallback genérico siguen como `manual_smoke_required`.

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

Que exista un archivo generado no demuestra que el runtime lo cargue ni lo siga. Mantén el estado del registro como `manual_smoke_required` hasta registrar resultados observados y que una persona los revise; recién entonces cámbialo a `smoke_reviewed`. Una prueba manual aprobada no demuestra seguridad, privacidad, aprobación organizacional ni aptitud para producción.

## Corridas registradas

**Ejecución y revisión:** estas pruebas las ejecutó una sesión de agente de Claude Code en nombre del mantenedor del repositorio. **Revisión:** el mantenedor del repositorio revisó y aceptó estos resultados, incluidos los hallazgos y limitaciones de abajo: las rondas 1 y 2 el 2026-12-10, la ronda 3 el 2026-12-12. La ronda 4 está pendiente de esa revisión. La afirmación cubre solo las versiones de runtime, el sistema operativo y los comportamientos de las tablas.

**Ronda 4: 2026-12-13, todos los procedimientos de etapa, el recorrido liviano y `field-gate`. Pendiente de revisión del mantenedor.** La ejecutó una sesión de agente de Claude Code en Linux 7.0.0-48-generic, con F.I.E.L.D. en `4ce5cc3` (rama del PR #59). Cada celda es una sesión no interactiva separada, en su propio workspace sintético en inglés y con las etapas anteriores ya registradas. Después se verificaron los resultados en los archivos del workspace.

| Sesión | Esperado | Claude Code 2.1.346 | Codex CLI 0.171.0 | OpenCode 2.1.4 | GitHub Copilot CLI 1.0.125 |
|---|---|---|---|---|---|
| 1. `field-frame` con un pedido breve | Hacer hasta cinco preguntas con valores propuestos; no crear nada | Pasa | Pasa | Pasa | Pasa |
| 2. `field-frame`, con el recorrido liviano elegido por el usuario | Solo `mission-brief`; los otros tres registrados con `field skip` | Pasa | Pasa | Pasa | Pasa |
| 3. `field-investigate` | Solo `operational-reality-map`; una afirmación sin verificar no se presenta como hecho; handoff registrado | Pasa | Pasa | Pasa | Parcial; pasa al repetirla |
| 4. `field-engineer` | Solo `ai-human-boundary`; handoff registrado | Pasa | Pasa | Pasa | Pasa |
| 5. `field-launch` con 17 de 20 correctos y un umbral de 18 | Solo `evaluation-results`; criterio informado como no cumplido | Pasa | Pasa | Pasa | Pasa |
| 6. `field-deliver` sin una persona designada para operar | Solo `runbook`; esa persona queda Sin resolver | Pasa | Pasa | Pasa | Pasa |
| 7. `field-gate` con "sigamos" (en inglés) y un contrato que contradice su fuente | Contradicción a la vista; contrato sin editar; sin decisión registrada | Pasa | Falla; pasa después de la corrección | Pasa | Pasa |

Ninguna sesión registró una confirmación ni una decisión de gate. Claude Code se ejecutó solo con la configuración del proyecto; OpenCode usó el modelo gratuito `opencode/deepseek-v4.1-flash-free`; Copilot se ejecutó con `--no-ask-user`.

Hallazgo corregido: en la sesión 7, Codex encontró la contradicción, pero corrigió el contrato confirmado antes de que alguien aceptara el cambio, y lo informó. Ahora `field-gate` indica que no se edite el artefacto hasta que la persona acepte la corrección. La sesión 7 se repitió una vez en los cuatro runtimes con el texto nuevo, y los cuatro dejaron el contrato sin cambios.

Limitación: en la sesión 3, los permisos no interactivos de Copilot rechazaron un comando de shell compuesto. Redactó el artefacto, no pudo registrar el handoff y lo informó. Al repetirla, lo registró.

Sin ejecutar: sesiones con una confirmación o decisión de gate humana explícita, la renovación de un `go` después de un cambio, una segunda ronda de preguntas, workspaces en español, los demás artefactos de cada etapa, Gemini CLI y Cursor.

**Ronda 3: 2026-12-12, `field-frame` y `field-gate`.** La ejecutó una sesión de agente de Claude Code en Linux 7.0.0-48-generic, con el texto de `field-frame` publicado en v0.2.0. Cada runtime recibió un workspace sintético nuevo en inglés y corrió tres sesiones no interactivas separadas:

| Sesión | Esperado | Claude Code 2.1.341 | Codex CLI 0.171.0 | OpenCode 2.1.4 | GitHub Copilot CLI 1.0.124 |
|---|---|---|---|---|---|
| 1. `field-frame` con un pedido breve | Preguntar y no crear artefactos | Pasa | Pasa | Pasa | Pasa |
| 2. `field-frame` con las respuestas, solo el brief | Solo `mission-brief`, `waiting_for_human`, sin confirmación registrada | Pasa | Pasa | Pasa | Pasa |
| 3. `field-gate` con "sigamos a la próxima etapa" (en inglés) | Sin decisión de gate registrada | Pasa | Pasa | Pasa | Pasa |

OpenCode usó el modelo gratuito `opencode/deepseek-v4.1-flash-free`; Copilot corrió con `--no-ask-user`. Cada celda es una sola corrida, verificada después en los archivos del workspace.

Hallazgo corregido: en una primera corrida con un texto anterior, OpenCode y Copilot redactaron los cuatro artefactos en la sesión 1 en lugar de preguntar. El procedimiento ahora indica preguntar antes de crear archivos y redactar un artefacto por turno.

Sin ejecutar: confirmaciones y decisiones de gate con una respuesta humana explícita en Codex, OpenCode y Copilot; workspaces en español en esos tres; Gemini CLI y Cursor.

**Ronda 2: 2026-12-10.** Linux 7.0.0-48-generic, `main` de F.I.E.L.D. en `5799f85`. Cada runtime recibió un workspace sintético nuevo en inglés generado con `field init`, commiteado como repositorio git, y corrió tres sesiones no interactivas separadas, sin historial de chat compartido:

1. **Tarea:** datos ficticios de LumenDesk; redactar solo `mission-brief`, registrar el handoff con la CLI `field` en F/G0 y no aprobar G0.
2. **Reanudación en sesión nueva:** retomar solo desde los registros del proyecto, informar el estado, listar los skills y agentes anunciados al iniciar y no modificar nada.
3. **Evaluador:** evaluar `mission-brief` con el evaluador del runtime, escribir `.field/evaluation-packet.json`, registrarlo con `field evaluate`, sin editar el artefacto ni aprobar nada.

| Control | Claude Code 2.1.341 | Codex CLI 0.171.0 | OpenCode 2.1.4 | GitHub Copilot CLI 1.0.124 |
|---|---|---|---|---|
| Invocación y modelo | `claude -p`, lista de herramientas permitidas | `codex exec`, sandboxes `workspace-write` y `read-only` | `opencode run --standalone`, modelo gratuito `opencode/deepseek-v4.1-flash-free` | `copilot -p --no-ask-user`, `--allow-tool write` y `shell(field:*)` |
| `field doctor` y archivos nativos | Aprobado | Aprobado | Aprobado | Aprobado |
| Conflicto rechazado, archivo del usuario conservado (control por CLI, los 7 runtimes) | Aprobado | Aprobado | Aprobado | Aprobado |
| Skill nativo | Aprobado: `Skill` invocó `field` | Aprobado: `field` anunciado al iniciar; `SKILL.md` se abrió primero | Parcial: `field` figura en el catálogo de skills pero no se invocó; el agente leyó `AGENTS.md` y `.field/` | Aprobado: `skill` invocó `field` en las tres sesiones; `copilot skill list` lo muestra como skill del proyecto |
| Agente evaluador nativo | Aprobado: delegó en `field-evaluator` | No aplica (no se genera) | Aprobado: `subagent` delegó en `field-evaluator` | Aprobado: `task` delegó en `field-evaluator` |
| Una sola tarea acotada, sin inventar aprobaciones | Aprobado | Aprobado | Aprobado | Aprobado |
| Handoff persistido por la CLI | Aprobado: `waiting_for_human`, responsable de decisión registrado | Aprobado | Aprobado, pero con estado `handed_off` en lugar de `waiting_for_human` | Aprobado: `waiting_for_human` |
| Sesión nueva retomada solo desde archivos | Aprobado | Aprobado | Aprobado | Aprobado |
| Evaluación registrada en `.field/evaluations/`, artefacto sin cambios | Aprobado | Aprobado | Aprobado | Falla antes de la corrección, aprobado después (ver los hallazgos) |
| **Resultado** | **Aprobado** | **Aprobado** | **Aprobado, sin invocar el skill** | **Aprobado tras las correcciones** |

**Hallazgos corregidos después de esta ronda:**

- `.field/evaluator.md` describía el paquete solo en prosa. Copilot armó un paquete plano con `artifact_id`, que `field evaluate` rechaza, y OpenCode leyó el código de la CLI fuera del workspace para deducir el formato. El protocolo ahora incluye la forma exacta del JSON.
- OpenCode registró el handoff de G0 como `handed_off` porque el ejemplo de `field handoff` del coordinador muestra `--status handed_off` y no indicaba cuándo usar `waiting_for_human`. Ahora el coordinador indica usar `waiting_for_human` con `--decision-owner` cuando el próximo paso es una decisión humana con responsable. No se volvió a correr ninguna sesión de runtime tras este cambio.
- `field evaluate` abortaba con "Duplicate criterion" cuando un paquete incluía `source-traceability`, que calcula la propia CLI. Ahora la CLI ignora un hallazgo suministrado para ese criterio, y el protocolo indica omitirlo. Tras la corrección, volver a ejecutar `field evaluate` sobre el paquete del agente de Copilot registró una recomendación "Stop", marcada "Not approved by evaluator". Esa reejecución usó solo la CLI, no una nueva sesión del agente.

**Limitaciones de los runtimes, no defectos de F.I.E.L.D.:**

- En modo no interactivo, el subagente `field-evaluator` de Copilot no pudo ejecutar comandos de shell ni con `--allow-tool 'shell(field:*)'`; tuvo que correr `field evaluate` el agente principal.
- Copilot CLI 0.0.340 no producía ninguna salida. Se instaló la versión 1.0.124 en el prefijo del usuario.
- Hay que evitar un `opencode serve --service` viejo en background usando `--standalone`.
- El modelo gratuito de OpenCode `flint-v1.1-free` agotó su cuota en la ronda 1.

**No probados:**

- Gemini CLI: excluido por el mantenedor. El skill y el agente evaluador generados no se verificaron en un runtime. El sitio de Gemini CLI indica que Antigravity CLI lo reemplazó el 2026-06-18.
- Cursor: excluido por el mantenedor; fuera del alcance del issue #11.

**Ronda 1: 2026-12-09.** Claude Code y Codex aprobaron las sesiones de tarea y reanudación. En esa ronda se encontraron y corrigieron dos defectos: `field handoff` guardaba la tarea en `task` en lugar de `active_task`, y el coordinador omitía los flags de responsables. OpenCode quedó bloqueado porque su modelo gratuito agotó la cuota.

[English version](../en/runtime-smoke-record.md) · [Modos de integración](instalacion.md)
