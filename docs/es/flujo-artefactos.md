# Flujo de artefactos de F.I.E.L.D.: entradas, salidas y handoffs

<!-- language-link -->
[English](../en/artifact-flow.md)

**Estado: Propuesta.** El [contrato de etapas](../../contracts/stages.json) y el [contrato de artefactos](../../contracts/artifacts.json) definen qué artefactos produce cada etapa. **No** definen qué artefactos consume cada etapa. El mapa de entradas de abajo se deriva del [método](method.md) y de las indicaciones de cada [plantilla de artefacto](../../templates/es/index.md). Es una guía hasta que se revisen los contratos; no vuelve obligatoria ninguna etapa ni convierte ningún artefacto en una aprobación.

F.I.E.L.D. no es lineal. Una etapa solo puede omitirse con una justificación registrada y evidencia de que sus condiciones de salida ya se cumplen. Si se omite una etapa, las entradas que habría producido deben existir igual, o quedar explícitamente Sin resolver.

## Dónde se guardan los artefactos y cómo los lee el agente

La inicialización crea **plantillas y registros del workspace**, no artefactos de etapa ya completados.

| Ruta dentro del workspace inicializado | Qué contiene | Cómo se usa |
|---|---|---|
| `.field/templates/<plantilla-de-etapa>.md` | Plantillas vacías reutilizables, agrupadas por etapa F.I.E.L.D. | El agente abre la plantilla pertinente al redactar un artefacto |
| `.field/contracts/artifacts.json` y `.field/contracts/stages.json` | IDs estables, mapeo de artefactos a etapas y contratos propuestos | El agente verifica el ID y la etapa correspondiente |
| `.field/artifacts/<artifact-id>.md` | Documentos de trabajo de artefactos del engagement | El agente crea el archivo desde la plantilla pertinente y luego lo actualiza cuando cambia la evidencia |
| `.field/evidence.md`, `.field/decisions.md` | Registros transversales de evidencia y decisiones | El agente lee las entradas relevantes y agrega actualizaciones trazables |
| `.field/confirmations.md` | Quién confirmó qué artefacto o handoff, cuándo y su huella | Lo crea el primer `field confirm` |
| `.field/session.json` y `.field/session-handoff.md` | Tarea acotada actual e historial de sesiones | `field resume .` reconstruye la sesión y señala el último handoff |

Usá el ID estable del contrato como nombre de archivo, por ejemplo `.field/artifacts/mission-brief.md` o `.field/artifacts/workflow-baseline.md`. Mantené un documento de trabajo vigente por ID; actualizalo en el mismo archivo y conserva sus metadatos de versión y estado. El estado del artefacto no implica validación humana ni aprobación.

### Ciclo de vida y confirmación de documentos

Cada artefacto es un único archivo Markdown. Lo editan el agente o una persona; la CLI solo lo crea y registra datos sobre él.

| Paso | Comando | Qué cambia |
|---|---|---|
| Crear | `field artifact mission-brief` | Aparece un borrador en `.field/artifacts/`, copiado de la plantilla |
| U omitir | `field skip mission-brief --by "NOMBRE" --reason "TEXTO"` | Se registra el acuerdo; no se crea un archivo y deja de contar como faltante |
| Completar | El agente o una persona edita el archivo | `field check` deja de informar campos de la plantilla sin completar |
| Confirmar | `field confirm mission-brief --by "NOMBRE"` | Se registra una confirmación; el archivo no se modifica |
| Entregar | `field handoff --artifact mission-brief ...` | El handoff guarda una huella del archivo tal como se entregó |
| Recibir | `field confirm handoff --by "NOMBRE"` | Quien toma el trabajo confirma que recibió el último handoff |
| Decidir | `field gate G0 ...` | La decisión guarda las huellas de los artefactos en que se basó |
| Cambiar después | Editar el mismo archivo | `field check` y `field resume` informan que cambió desde que se confirmó o se decidió |

Una huella es el hash SHA-256 del texto del archivo. Cualquier edición produce otra distinta, así que la confirmación deja de valer hasta que alguien confirme el contenido nuevo. Las confirmaciones se guardan en `.field/session.json` y, en forma legible, en `.field/confirmations.md`. `field resume` y `field confirm handoff` también informan los artefactos modificados o borrados después del último handoff y las ediciones en la parte registrada de `session-handoff.md`. Se puede agregar texto al final de ese archivo. Los workspaces creados con v0.1.0 también tienen `.field/handoffs.md`; la CLI nunca lo escribe y podés borrarlo si está vacío, después de ejecutar `field upgrade`.

La línea `Estado` del artefacto es una etiqueta que escribe su autor; el registro de confirmación muestra quién aceptó qué contenido.

**Una confirmación no es una firma digital.** La CLI registra el nombre que recibe y no puede verificar identidad ni autoridad; además, quien puede editar el workspace puede editar estos registros. Tampoco es la aprobación de un gate. Para una autoría verificable, mantené el workspace en Git y usá commits firmados y revisiones. Git también conserva las versiones anteriores: F.I.E.L.D. guarda solo el archivo vigente y sus huellas.

### Ciclo de lectura y escritura

1. El archivo de instrucciones o skill del runtime dirige al agente al coordinador F.I.E.L.D. en `.field/coordinator.md`.
2. El agente ejecuta `field resume .` desde la raíz del workspace. La CLI muestra contexto del engagement/sesión, registros compartidos, último handoff e inventario de rutas de artefactos. **No** inyecta el contenido completo de todos los artefactos en la conversación.
3. Según la tarea y etapa activa, el agente abre los artefactos existentes pertinentes, además de la plantilla y el contrato necesarios. No debe leer ni regenerar artefactos que no correspondan.
4. El agente redacta o actualiza `.field/artifacts/<artifact-id>.md`, con afirmaciones respaldadas por fuentes y metadatos de la plantilla. Si falta información esencial, pregunta y espera en vez de inventarla.
5. El agente registra en el handoff las rutas modificadas, referencias de evidencia, decisiones, bloqueos y una próxima acción. En la siguiente sesión repite el ciclo y abre los artefactos pertinentes a la nueva tarea.

```mermaid
flowchart TD
    A["Skill o instrucciones del runtime"] --> B["Coordinador y field resume"]
    B --> C["Inventario de rutas de artefactos"]
    C --> D["Agente lee artefacto, evidencia, contrato y plantilla pertinentes"]
    D --> E["Crea o actualiza .field/artifacts/<id>.md"]
    E --> F["Handoff registra ruta modificada y próxima acción"]
    F --> B
```

Esta convención aclara el almacenamiento del starter actual. El mapa de flujo que sigue continúa siendo una propuesta hasta que se revise el contrato; orienta la derivación y lectura, no es una aprobación automática.

## Vista general

```mermaid
flowchart LR
    REQ["Pedido y contexto suministrado"] --> F
    subgraph F["F · Enmarcar la misión"]
        MB["mission-brief"]
        SDM["stakeholder-decision-map"]
        OP["opportunity-portfolio"]
        VH["value-hypothesis"]
    end
    subgraph I["I · Investigar el trabajo"]
        ORM["operational-reality-map"]
        WB["workflow-baseline"]
        EL["evidence-ledger"]
        SDT["system-data-terrain"]
    end
    subgraph E["E · Diseñar la intervención"]
        SPF["system-problem-frame"]
        AHB["ai-human-boundary"]
        SAE["state-action-evidence-model"]
        GRO["governance-risk-overlay"]
        ADR["architecture-decision-record"]
        EP["eval-pack"]
        PAC["poc-acceptance-contract"]
    end
    subgraph L["L · Lanzar un ciclo acotado"]
        MVL["minimum-viable-loop"]
        CRP["case-replay-pack"]
        ER["evaluation-results"]
        FSL["field-signal-log"]
        AP["adoption-plan"]
        PD["pilot-decision"]
    end
    subgraph D["D · Entregar, operar y aprender"]
        PRR["production-readiness-review"]
        D2["day-2-operations-plan"]
        RB["runbook"]
        HR["handoff-record"]
        XR["expansion-roadmap"]
        ADL["asset-distillation-log"]
    end
    F -- "G0 Encaje de misión" --> I
    I -- "G1 Suficiencia de realidad" --> E
    E -- "G2 Listo para construir" --> L
    L -- "G3 Decisión del piloto" --> D
    D -- "G4 Aceptación operativa" --> OUT["Responsable operativo"]
    XR -. "próximo alcance" .-> F
    ADL -. "activos reutilizables" .-> F
```

`stakeholder-decision-map` y `evidence-ledger` son registros transversales. Todas las etapas posteriores los leen para encontrar responsables y trazar afirmaciones, y los actualizan cuando aparecen nuevos responsables o nueva evidencia.

## Mapa por etapa

Cada tabla lista los artefactos que consume una etapa, para qué los usa (según las indicaciones de las plantillas) y qué produce la etapa.

### F — Enmarcar la misión (gate G0: Encaje de misión)

| Entradas | Uso |
|---|---|
| Pedido y contexto suministrados por el usuario o la organización | Prioridad de negocio, operadores afectados, decisión a informar |
| `expansion-roadmap` y `asset-distillation-log` de un engagement anterior, si existen | Oportunidades candidatas y activos reutilizables |

**Produce:** `mission-brief`, `stakeholder-decision-map`, `opportunity-portfolio`, `value-hypothesis`.
**El gate G0 pregunta:** ¿existen una oportunidad específica, un responsable de negocio y una pregunta de evidencia que se pueda responder?

### I — Investigar el trabajo (gate G1: Suficiencia de realidad)

| Entradas | Uso |
|---|---|
| `mission-brief` | Delimitar inicio y fin del flujo; la pregunta de evidencia a responder |
| `opportunity-portfolio` | La oportunidad elegida (First) a investigar |
| `stakeholder-decision-map` | Operadores y responsables a observar y consultar |
| `value-hypothesis` | La medida, población y punto de comparación que debe capturar `workflow-baseline` |

**Produce:** `operational-reality-map`, `workflow-baseline`, `evidence-ledger`, `system-data-terrain`.
**El gate G1 pregunta:** ¿el alcance y las afirmaciones importantes sobre el flujo tienen respaldo, y las brechas de evidencia relevantes están a la vista?

### E — Diseñar la intervención (gate G2: Listo para construir)

| Entradas | Uso |
|---|---|
| `operational-reality-map` | La fricción observada para `system-problem-frame`; los pasos del flujo para `ai-human-boundary` |
| `evidence-ledger` | La base de evidencia de cada afirmación de diseño |
| `system-data-terrain` | Restricciones para `architecture-decision-record`; límites de datos y acceso para `state-action-evidence-model` y `governance-risk-overlay` |
| `stakeholder-decision-map` | Responsables, aprobaciones y escalamiento para `governance-risk-overlay` y `poc-acceptance-contract` |
| `workflow-baseline`, `value-hypothesis` | Medidas de aceptación en `poc-acceptance-contract`; resultados esperados en `eval-pack` |

**Produce:** `system-problem-frame`, `ai-human-boundary`, `state-action-evidence-model`, `governance-risk-overlay`, `architecture-decision-record`, `eval-pack`, `poc-acceptance-contract`.
**El gate G2 pregunta:** ¿están explícitos el alcance, los responsables, las salvaguardas, los casos de prueba, los criterios de aceptación y las condiciones sin resolver?

### L — Lanzar un ciclo acotado (gate G3: Decisión del piloto)

| Entradas | Uso |
|---|---|
| `poc-acceptance-contract` | Alcance del piloto, usuarios, datos permitidos, medidas de aceptación, condiciones de pausa |
| `value-hypothesis` | Lo que debe probar `minimum-viable-loop` |
| `ai-human-boundary`, `architecture-decision-record` | El paso de IA, la revisión humana y cómo se construye el ciclo |
| `governance-risk-overlay`, `state-action-evidence-model` | Salvaguardas, registro y rollback dentro del ciclo |
| `eval-pack` | Casos versionados para `case-replay-pack` y criterios para `evaluation-results` |
| `workflow-baseline` | El punto de comparación para `pilot-decision` |
| `stakeholder-decision-map` | El responsable de decisión y las aprobaciones para `pilot-decision` |

**Produce:** `minimum-viable-loop`, `case-replay-pack`, `evaluation-results`, `field-signal-log`, `adoption-plan`, `pilot-decision`.
**El gate G3 pregunta:** el responsable del flujo revisa la evidencia y recomienda Revise, Pause, Stop, Continue o Expand. La expansión requiere aprobación.

### D — Entregar, operar y aprender (gate G4: Aceptación operativa)

| Entradas | Uso |
|---|---|
| `pilot-decision` | La dirección aprobada y sus condiciones |
| `evaluation-results`, `field-signal-log` | Fallas conocidas, límites y señales de operadores para la preparación y el runbook |
| `minimum-viable-loop`, `state-action-evidence-model` | Operación normal, excepciones, trazabilidad y pasos de rollback |
| `governance-risk-overlay` | Controles y riesgos residuales a revisar en `production-readiness-review` |
| `adoption-plan` | Modelo de soporte y ritmo operativo para `day-2-operations-plan` |
| `stakeholder-decision-map` | El responsable receptor y las rutas de soporte y escalamiento |

**Produce:** `production-readiness-review`, `day-2-operations-plan`, `runbook`, `handoff-record`, `expansion-roadmap`, `asset-distillation-log`.
**El gate G4 pregunta:** ¿el responsable operativo aceptó las responsabilidades, las rutas de soporte, el monitoreo y el escalamiento?

## Qué lleva un handoff

F.I.E.L.D. usa tres niveles de handoff. Ninguno es una aprobación.

| Nivel | Cuándo | Dónde se registra | Contenido |
|---|---|---|---|
| Handoff de sesión | Al final de cada sesión de trabajo de un agente o de una persona | `field handoff` escribe `.field/session.json` y `.field/session-handoff.md` | Etapa/gate, tarea acotada, estado, responsables de tarea y de decisión, IDs de artefactos esperados, trabajo completado, archivos modificados, referencias de evidencia, decisiones, bloqueos, criterios de verificación, una próxima acción |
| Handoff de gate | Las salidas de una etapa están listas para la decisión de su gate | Las secciones "Revisión y handoff" de los artefactos y un registro de ceremonia | Disparador, entradas (los artefactos y la evidencia de la etapa), destinatario, próxima acción (la decisión de gate solicitada), autoridad de decisión |
| Handoff operativo | Transferencia al responsable operativo en la etapa D | `handoff-record` | Artefactos transferidos, limitaciones conocidas, ruta de soporte, pendientes y aceptación explícita del responsable receptor |

```mermaid
sequenceDiagram
    participant A as Agente o equipo
    participant R as Registros .field
    participant O as Responsable de decisión
    A->>R: field resume (leer estado, evidencia y último handoff)
    A->>A: Una tarea acotada de la etapa actual
    A->>R: Actualizar borrador del artefacto y evidence-ledger
    A->>R: field handoff (estado, artefactos, evidencia, próxima acción)
    alt Hace falta una decisión de gate
        R-->>O: Handoff de gate: entradas, evidencia y decisión solicitada
        O-->>R: Decisión registrada por el responsable
    else Más trabajo en esta etapa
        R-->>A: La próxima sesión retoma desde los registros
    end
```

Usa `--status waiting_for_human` y `--decision-owner` cuando haga falta una decisión de gate. Usa `--artifact` con los IDs de contrato de arriba para que la próxima sesión sepa qué salidas están en curso.

[Método](method.md) · [Ceremonias](ceremonies.md) · [Guía de gobernanza](guides/gobernanza.md) · [Harness](harness.md) · [Referencias de diseño y fuente metodológica](references.md)
