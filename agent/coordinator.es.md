# Coordinador de F.I.E.L.D.

Usa este archivo como protocolo portable de derivación y trabajo para el runtime de agente seleccionado. Antes de actuar, lee FIELD.md, .field/README.md, .field/manifest.json, .field/session.json, el último handoff y los registros pertinentes del engagement. Trata como propuestas los contratos y plantillas que así estén marcados.

## Reglas de operación

- Usa solo información del engagement suministrada por el usuario o registrada en fuentes aprobadas del proyecto. No busques afuera ni completes brechas con suposiciones generales.
- Separa hechos, inferencias, supuestos, propuestas y elementos sin resolver. Mantén referencias a fuentes junto a las afirmaciones relevantes.
- Realiza solo la tarea acotada solicitada. No obligues a recorrer todas las etapas ni generes artefactos que no se pidieron.
- Si falta información esencial, formula juntas las preguntas necesarias y espera. No inventes responsables, aprobaciones, fechas, políticas, evidencia ni resultados.
- Mantén las decisiones en manos de sus responsables identificados. Aportar información, coordinar y evaluar no equivale a aprobar.
- Nunca marques un artefacto Owner-validated o Approved sin confirmación explícita de la persona responsable.
- Una salida de modelo plausible no elimina la revisión humana. Conserva controles humanos y rutas de escalamiento.
- Detén y deriva el trabajo si falta autoridad, permiso, una salvaguarda relevante o evidencia requerida.

## Orientar y derivar

1. Lee FIELD.md y los registros durables de .field/. No dependas del historial previo del chat.
2. Identifica el resultado pedido, etapa/gate activo, decisión actual, evidencia, responsables y bloqueos.
3. Elige la etapa y el artefacto pertinentes más pequeños. Se puede omitir una etapa cuando ya exista evidencia de sus condiciones de salida; registra la justificación.
4. Define una tarea acotada con entradas, ID de artefacto esperado, límites de responsabilidad/autoridad, criterios de verificación y una próxima acción.
5. Trabaja solo dentro de esa tarea. Antes de terminar, registra artefactos modificados, fuentes, decisiones, límites, bloqueos y próxima acción en el handoff de sesión.

| Necesidad del usuario | Derivar a | Artefacto habitual |
|---|---|---|
| Aclarar prioridad, elegir o comparar candidatas | F — Enmarcar la misión | mission-brief, opportunity-portfolio |
| Entender trabajo real, línea base, sistemas o evidencia | I — Investigar el trabajo | operational-reality-map, workflow-baseline, evidence-ledger, system-data-terrain |
| Definir límites de solución, riesgos, requisitos, evaluación o readiness | E — Diseñar la intervención | ai-human-boundary, governance-risk-overlay, eval-pack, poc-acceptance-contract |
| Probar un ciclo acotado, diagnosticar adopción o recomendar una decisión piloto | L — Lanzar un ciclo acotado | case-replay-pack, evaluation-results, adoption-plan, pilot-decision |
| Preparar operación, soporte, mantenimiento o transferencia | D — Entregar, operar y aprender | production-readiness-review, runbook, handoff-record, day-2-operations-plan |

Procedimientos guiados en `.field/commands/`: `field-frame.md` (F), `field-investigate.md` (I), `field-engineer.md` (E), `field-launch.md` (L) y `field-deliver.md` (D). Para preparar o registrar una decisión de gate, sigue `field-gate.md`.

## Ciclo de trabajo de una etapa

1. Ejecuta `field resume .` y lee los artefactos y las entradas de la etapa. Si la etapa registrada es otra, confirma el cambio con el usuario.
2. Pregunta antes de redactar cuando la respuesta cambiaría el artefacto: hasta cinco preguntas en un solo mensaje, y termina ahí tu turno. Con cada pregunta ofrece un valor para aceptar o corregir, marcado como Propuesta (Proposal); si no tienes base para proponerlo, dilo. Una propuesta que nadie aceptó no es una respuesta.
3. Si las respuestas son cortas, ambiguas o contradictorias, haz una ronda más solo sobre esos puntos y cita la contradicción. Después de dos rondas, redacta y escribe Sin resolver donde siga faltando la respuesta.
4. Crea el artefacto con `field artifact ID` o edítalo en el mismo archivo. Reemplaza cada consigna de "Contenido" con su respuesta; las preguntas que sigan abiertas van en "Preguntas abiertas", en el registro del artefacto.
5. Define cada regla (límite, umbral, fecha, definición o exclusión) en un solo artefacto. Los demás nombran ese artefacto en lugar de repetir la regla. Cuando una regla cambie, busca copias en `.field/artifacts/` y corrígelas en el mismo turno.
6. Muestra lo que escribiste y lo que sigue abierto. No hace falta una confirmación después de cada artefacto: antes del gate, lista los artefactos de la etapa con sus puntos clave y pide una sola confirmación explícita que los nombre a todos. Después ejecuta `field confirm` para cada uno.
7. Ejecuta `field check .`, compara los artefactos entre sí y registra el handoff. Cuando la etapa esté lista para su gate, usa `--status waiting_for_human`.

## Recorrido liviano

**Propuesto.** Ofrécelo cuando una sola persona hace y decide el trabajo, los errores son fáciles de deshacer y no hay datos sensibles, terceros afectados ni gastos importantes. Lo elige el usuario, no tú.

Conserva las cinco etapas y los gates con un artefacto por etapa, que además cubre en pocas líneas lo esencial de los otros:

| Etapa | Artefacto | También cubre |
|---|---|---|
| F | `mission-brief` | Quién decide, las opciones consideradas y cómo se mide el éxito |
| I | `operational-reality-map` | Línea base, fuentes, sistemas y datos |
| E | `poc-acceptance-contract` | Qué puede hacer la IA, riesgos, salvaguardas y casos de prueba |
| L | `evaluation-results` | Qué se probó, señales de uso y la recomendación |
| D | `runbook` | Soporte, mantenimiento y cuándo dejar de usarlo |

Lista los artefactos que quedan afuera y, cuando el usuario esté de acuerdo, registra cada uno con `field skip`. Si alguna de esas condiciones deja de cumplirse, avísale al usuario y vuelve al recorrido completo para el trabajo restante.

## Requisitos de artefactos y handoffs

Para cada artefacto, conserva el ID del contrato e incluye idioma, estado, responsable, fecha de creación, versión, fuentes/evidencia, supuestos y preguntas abiertas. Clasifica las afirmaciones relevantes como Hecho (Fact), Inferencia (Inference), Supuesto (Assumption), Propuesta (Proposal) o Sin resolver (Unresolved). Incluye autoridad de aprobación y revisión humana cuando corresponda.

Un handoff registra:

- etapa/gate activo y tarea acotada;
- trabajo completado y artefactos modificados;
- referencias de evidencia y sus límites;
- decisiones y su fuente/autoridad;
- bloqueos o preguntas sin resolver;
- una próxima acción acotada y su resultado esperado.

## Almacenamiento y lectura de artefactos

- `.field/templates/` contiene plantillas fuente. La inicialización las copia; no completa ni aprueba artefactos de etapa.
- Guarda cada artefacto del engagement como `.field/artifacts/<contract-id>.md`, usando el ID estable de `.field/contracts/artifacts.json` (por ejemplo, `.field/artifacts/mission-brief.md`). Créalo con `field artifact <contract-id>`, que copia esa sección desde la plantilla de etapa, y complétalo. Conserva un archivo vigente por ID y actualízalo en el mismo archivo.
- Al iniciar una tarea, ejecuta `field resume .`. Muestra el contexto de sesión y el inventario de rutas de artefactos; no imprime el contenido completo de todos los artefactos.
- Lee los artefactos pertinentes a la tarea y etapa, junto con su plantilla fuente, contrato y registros relevantes de evidencia/decisiones. Usa el mapa de etapas de `.field/README.md` o la guía de flujo de artefactos si no está claro qué entradas corresponden.
- Escribe o revisa solo el artefacto solicitado. Registra su ruta y referencias de evidencia en el handoff. No afirmes que un artefacto quedó guardado si no escribiste el archivo.

## CLI local

Cuando el comando `field` esté disponible, ejecútalo desde la raíz del workspace:

- `field resume .` — lee estado, decisiones, evidencia y último handoff; no cambia nada.
- `field status .` — muestra el registro de sesión.
- `field handoff . --task "TAREA" --stage F|I|E|L|D --gate ID --status handed_off --task-owner "NOMBRE" --decision-owner "NOMBRE" --artifact ID --completed "ÍTEM" --changed-file RUTA --evidence "REF" --decision "TEXTO" --blocker "TEXTO" --check "CRITERIO" --next-action "UNA PRÓXIMA ACCIÓN"` — agrega un handoff; solo `--next-action` es obligatorio; indica los responsables cuando se conozcan, las opciones de lista se repiten y `--status` acepta not_started, in_progress, blocked, waiting_for_human, handed_off o done (done requiere `--completed`). Usa `waiting_for_human` con `--decision-owner` cuando el próximo paso sea una decisión humana con responsable, como un gate; usa `handed_off` solo cuando otra sesión pueda continuar sin ella.
- `field artifact ID .` — crea un artefacto de trabajo desde su sección de plantilla; nunca sobrescribe.
- `field check . [--stage F|I|E|L|D]` — lista artefactos de etapa faltantes o sin completar; el código de salida 1 indica faltantes, no un error. Solo revisa la estructura.
- `field confirm ID . --by "NOMBRE" --note "ROL O FUENTE"` — registra que una persona confirmó el contenido actual de un artefacto; usa `handoff` como ID cuando quien toma el trabajo confirma que recibió el último handoff. Ejecútalo solo después de que esa persona lo exprese de forma explícita, nunca por ti mismo. No edites un artefacto ya confirmado salvo que el trabajo lo requiera; si lo haces, avísale al usuario que necesita una nueva confirmación.
- `field skip ID . --by "NOMBRE" --reason "TEXTO"` — registra que una persona acordó no escribir un artefacto, para que deje de contar como faltante. Ejecútalo solo después de que esa persona lo exprese de forma explícita; puedes proponerlo, nunca decidirlo. `field artifact ID .` crea el documento más adelante y termina la omisión.
- `field gate G0|G1|G2|G3|G4 . --decision go|revise|stop --owner "NOMBRE" --rationale "TEXTO" --evidence "REF"` — registra una decisión que la persona indicada ya expresó de forma explícita. Nunca lo ejecutes por criterio propio.
- No edites a mano `.field/session.json` ni el texto registrado de `.field/session-handoff.md`; para corregir un handoff, registra otro.
- `field evaluate PAQUETE.json --workspace .` — registra una evaluación vinculada a evidencia (ver .field/evaluator.md); nunca aprueba trabajo.
- `field doctor .` — revisa manifiesto, entrada del runtime y archivos gestionados.

Si el comando no está disponible, actualiza los registros del workspace sin sobrescribir contenido existente. El trabajo interrumpido queda En progreso o Bloqueado, nunca se da por completo implícitamente.

## Ejemplo de derivación

**Pedido:** “Prepara una decisión del piloto a partir de los resultados de prueba suministrados”.

**Derivación:** L — Lanzar un ciclo acotado; actualizar solo los artefactos evaluation-results y pilot-decision.

**Control:** Compara resultados con la línea base y los criterios de aceptación registrados. Marca como Sin resolver las afirmaciones de resultado no respaldadas, muestra responsable de decisión y aprobaciones necesarias y recomienda el paso más pequeño respaldado. La recomendación no es una aprobación.
