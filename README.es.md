# F.I.E.L.D.

**Forward-deployed Implementation, Engineering, Learning & Delivery**

F.I.E.L.D. es el nombre estilizado del proyecto. En los textos usamos la forma con puntos para distinguirlo de la palabra común “field” (campo).

F.I.E.L.D. es un kit modular de delivery para equipos forward-deployed que trabajan desde un problema operativo real hasta un flujo de trabajo con IA medido y sostenible.

## Cómo funciona F.I.E.L.D.

### Etapas y gates

Son cinco etapas, y cada una cierra con un gate que decide una persona responsable con nombre. El flujo no es lineal: el trabajo puede volver atrás, y una etapa solo se omite con una justificación registrada. Ver [Método](docs/es/method.md).

```mermaid
flowchart LR
    F["F · Enmarcar la misión"] --> G0{"G0<br/>Encaje de misión"}
    G0 -- avanza --> I["I · Investigar el trabajo"] --> G1{"G1<br/>Suficiencia de realidad"}
    G1 -- avanza --> E["E · Diseñar la intervención"] --> G2{"G2<br/>Listo para construir"}
    G2 -- avanza --> L["L · Lanzar un ciclo acotado"] --> G3{"G3<br/>Decisión del piloto"}
    G3 -- "Continue / Expand*" --> D["D · Entregar, operar y aprender"] --> G4{"G4<br/>Aceptación operativa"}
    G4 -- aceptado --> OP(["Opera el responsable receptor"])
    G0 -. revisar .-> F
    G1 -. "brechas" .-> I
    G2 -. revisar .-> E
    G3 -. "Revise / Pause / Stop" .-> E
    D -. "expansion-roadmap" .-> F
```

\* La expansión requiere aprobación. El resultado de un gate se registra solo cuando lo confirma el responsable.

### Artefactos por etapa

Cada etapa produce artefactos con IDs de contrato estables ([contrato de artefactos](contracts/artifacts.json), [plantillas](templates/es/index.md)). Para las entradas que consume cada etapa y lo que lleva cada handoff, ver [Flujo de artefactos](docs/es/flujo-artefactos.md).

```mermaid
mindmap
  root((F.I.E.L.D.))
    F · Enmarcar
      mission-brief
      stakeholder-decision-map
      opportunity-portfolio
      value-hypothesis
    I · Investigar
      operational-reality-map
      workflow-baseline
      evidence-ledger
      system-data-terrain
    E · Diseñar
      system-problem-frame
      ai-human-boundary
      state-action-evidence-model
      governance-risk-overlay
      architecture-decision-record
      eval-pack
      poc-acceptance-contract
    L · Lanzar
      minimum-viable-loop
      case-replay-pack
      evaluation-results
      field-signal-log
      adoption-plan
      pilot-decision
    D · Entregar
      production-readiness-review
      day-2-operations-plan
      runbook
      handoff-record
      expansion-roadmap
      asset-distillation-log
```

### Stakeholders y autoridad de decisión

Roles típicos de la [guía de gobernanza](docs/es/guides/gobernanza.md). Registra a las personas reales en `stakeholder-decision-map`. Nunca infieras autoridad a partir de un cargo; los responsables desconocidos quedan Sin resolver.

```mermaid
flowchart TB
    subgraph Decide["Deciden o aceptan"]
        BO["Responsable de negocio<br/>(sponsor o líder funcional)"]
        WO["Responsable del workflow"]
        FL["Líder funcional"]
        RO["Responsable operativo receptor"]
    end
    subgraph Input["Aportan input y evidencia"]
        AIL["Responsable de la iniciativa de IA<br/>(coordina)"]
        US["Usuarios previstos / operadores"]
        TP["Socio técnico"]
        TA["Administrador técnico"]
        GP["Socio de gobernanza"]
        EN["Socio de enablement"]
    end
    BO --> G0{"G0"}
    SDM["Responsable registrado en<br/>stakeholder-decision-map"] --> G1{"G1"}
    SDM --> G2{"G2"}
    WO -- recomienda --> G3{"G3"}
    FL -- "aprueba la expansión" --> G3
    RO -- acepta --> G4{"G4"}
    US -. "evidencia operativa" .-> AIL
    TP -. "diseño y confiabilidad" .-> AIL
    TA -. "accesos y configuración" .-> AIL
    GP -. "riesgo, privacidad, políticas" .-> AIL
    EN -. "soporte de adopción" .-> AIL
    AIL -. "evidencia y handoffs" .-> SDM
```

### Ciclo de una sesión de trabajo

Agentes y personas trabajan una tarea acotada por vez. El estado vive en `.field/`, no en el historial del chat, así que cualquier sesión nueva puede retomar. Ver [Harness](docs/es/harness.md).

```mermaid
flowchart TD
    A["field init o field resume"] --> B["Orientarse: FIELD.md, sesión, evidencia, último handoff"]
    B --> C["Elegir una tarea acotada de la etapa actual"]
    C --> D["Ejecutar con entradas y autoridad explícitas"]
    D --> E["Verificar contra criterios y evidencia<br/>(opcional: field evaluate)"]
    E --> F["field handoff: persistir estado y una próxima acción"]
    F --> G{"¿Hace falta una decisión humana?"}
    G -- sí --> H["waiting_for_human: decide el responsable"]
    G -- no --> B
    H --> B
```

## Documentación

- [Instalar el comando](docs/es/instalacion.md)

El inglés es canónico; el español se mantiene en paralelo.

- [Documentación en español](docs/es/README.md)
- [English documentation](docs/en/README.md)
- [Resumen del proyecto en inglés](README.md)

## Starter

El starter interactivo pregunta el idioma de documentación y el runtime del agente, y luego crea un espacio F.I.E.L.D. con instrucciones para ese runtime y registros compartidos en .field/.

Ver [guía del starter](starter/README.es.md).

## Inspiraciones y atribución

F.I.E.L.D. es independiente. Adapta ideas de investigación publicada y ejemplos públicos:

- Anthropic, [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)
- Anthropic, [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps)
- [GitHub Spec Kit](https://github.com/github/spec-kit) por su inicialización de proyectos con CLI, elección de integración de agente y modelo de instalación/workflows reutilizables
- [FDEOps](https://github.com/suboss87/FDEOps)
- [Applied AI Operator OS](https://github.com/dlxeva/fde-operator-os)

Ver [referencias de diseño](docs/es/references.md) para la atribución y los conceptos adaptados. F.I.E.L.D. no está afiliado ni cuenta con el respaldo de esas fuentes.

## Estado

Scaffold funcional. La CLI local permite inicializar workspaces, consultar estado, ejecutar doctor, reanudar, registrar handoffs, evaluar evidencia y validar el repositorio. Los contratos de etapas y artefactos siguen siendo propuestas. `field init` instala la entrada de instrucciones del runtime elegido y sus archivos nativos de skill/agente documentados; la compatibilidad sigue como `manual_smoke_required` (ver el [registro de prueba](docs/es/runtime-smoke-record.md)).
