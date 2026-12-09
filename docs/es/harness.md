# Arquitectura del harness F.I.E.L.D.

**Estado: Propuesta.** Este documento define el ciclo previsto entre runtimes. No afirma que la CLI, el almacenamiento de sesiones o los adaptadores ya estén implementados. Los contratos de etapas y artefactos siguen siendo propuestas hasta su revisión.

## Objetivos de diseño

- Continuar un engagement entre sesiones nuevas del agente usando archivos del proyecto, no el historial del chat.
- Dar a un runtime de agente seleccionado un método F.I.E.L.D. portable y una tarea acotada por vez.
- Mantener visibles la evidencia, las decisiones, la autoridad y las preguntas sin resolver.
- Hacer útiles las operaciones locales sin que F.I.E.L.D. llame a APIs de modelos ni almacene credenciales del proveedor.
- Detenerse ante información esencial faltante o una decisión que corresponda a una persona responsable.

## Límites entre componentes

| Componente | Es responsable de | No es responsable de |
|---|---|---|
| Núcleo F.I.E.L.D. | Contratos de etapas y artefactos, instrucciones, plantillas, reglas del ciclo y criterios de validación | Aprobación de negocio, credenciales del proveedor o ejecución de un modelo |
| Adaptador de runtime | Skill, agente, comando nativo o fallback documentado por archivo de instrucciones para el runtime elegido | El método canónico o el registro durable del proyecto |
| CLI y scripts F.I.E.L.D. | Inicializar un workspace; inspeccionar, validar y actualizar el estado local; preparar handoffs | Elegir modelo/proveedor, llamar APIs o tomar decisiones de aprobación |
| Modelo/proveedor | Capacidades y ejecución configuradas por el usuario dentro del runtime seleccionado | La fuente de verdad de F.I.E.L.D. o los derechos de decisión de la organización |
| Responsables humanos | Aportar contexto, validar el trabajo, aceptar responsabilidades operativas y decidir dentro de su autoridad | Completar automáticamente decisiones mediante el harness |
| Planificador/evaluador opcional | Descomponer trabajo complejo o evaluar evidencia de forma independiente contra criterios explícitos | Aprobar, aceptar el trabajo operativo o exigir un patrón multiagente |

El workspace dentro de `.field/` es la fuente durable del estado del engagement. La conversación con el agente es contexto temporal de trabajo. Un adaptador de runtime dirige al agente a las instrucciones F.I.E.L.D. y los registros del workspace; debe ser delgado y no bifurcar el método.

## Ciclo de vida

```mermaid
flowchart TD
    A["Inicializar o reanudar"] --> B["Orientar con FIELD.md y registros .field"]
    B --> C["Derivar una tarea acotada"]
    C --> D["Ejecutar con entradas y autoridad explícitas"]
    D --> E["Verificar criterios y evidencia"]
    E --> F["Guardar cambios y preparar handoff"]
    F --> G{"¿Decisión humana o más trabajo?"}
    G -->|"Requiere decisión"| H["Esperar al responsable"]
    G -->|"Continuar"| B
```

| Paso | Entradas | Acción | Salida durable | Límite y recuperación |
|---|---|---|---|---|
| Inicializar | Directorio destino, idioma, runtime, nombre del engagement | Inspeccionar conflictos y luego crear el workspace F.I.E.L.D. seleccionado | Instrucciones, plantillas localizadas, registros `.field/`, manifiesto | Informar conflictos antes de escribir; no sobrescribir silenciosamente |
| Reanudar | `FIELD.md`, manifiesto, tarea activa, registros de evidencia/decisiones y último handoff | Reconstruir el estado actual y mostrárselo al usuario | Resumen de reanudación; no inferir decisiones nuevas | Si el estado falta o es inconsistente, informar la brecha y detenerse antes de modificar el registro |
| Orientar | Resumen de reanudación y pedido actual | Identificar etapa/gate, responsables, evidencia, bloqueos y decisión actual | Una próxima tarea propuesta | Agrupar preguntas esenciales y esperar si hacen falta respuestas |
| Derivar | Pedido, estado e IDs de contratos | Elegir la tarea F.I.E.L.D. pertinente más pequeña; se pueden omitir etapas con justificación | Descripción de tarea con artefacto y verificaciones esperadas | No forzar una cascada ni abrir varias tareas activas por defecto |
| Ejecutar | Descripción de tarea, evidencia suministrada, archivos autorizados | Trabajar dentro del alcance y autoridad indicados | Borrador de artefacto o cambios de código con afirmaciones trazables | Etiquetar hechos, inferencias, supuestos, propuestas y pendientes |
| Verificar | Artefactos modificados, fuentes y criterios explícitos | Comprobar integridad y límites de evidencia; evaluación independiente solo si se justifica | Hallazgos y revisiones sugeridas | Evidencia ausente o contradictoria es una brecha, nunca una aprobación automática |
| Guardar y hacer handoff | Estado, cambios, hallazgos y bloqueos | Guardar estado fuera del chat y preparar una próxima acción acotada | Registros actualizados y handoff de sesión | El trabajo interrumpido sigue En progreso o Bloqueado |
| Decisión humana | Decisión requerida y responsable identificado | Presentar evidencia, incertidumbre y pedido de decisión | Decisión confirmada por la persona, si fue suministrada | Esperar; el harness no puede crear una aprobación ni aprobar por la persona |

## Modelo de estado

El progreso de sesión es distinto del estado de un artefacto. Los siguientes valores de máquina son **propuestos** y no deben reemplazar los estados de artefacto en `contracts/artifacts.json`.

| Estado de sesión | Significado |
|---|---|
| `not_started` | No comenzó ninguna tarea acotada |
| `in_progress` | La tarea está en curso y aún no cumple sus criterios de verificación |
| `blocked` | No puede continuar por falta de una entrada, dependencia o condición |
| `waiting_for_human` | Se requiere una decisión, confirmación o aprobación humana identificada |
| `handed_off` | La sesión terminó con un handoff durable y una próxima acción |
| `done` | La tarea acotada cumplió sus verificaciones; esto no significa que el engagement o una aprobación humana estén completos |

Un registro de sesión debería identificar el engagement y runtime, etapa/gate activos, tarea acotada, IDs de artefactos esperados, responsable de la tarea o de la decisión cuando se conozca, criterios de verificación, estado, archivos modificados, referencias de evidencia, decisiones, bloqueos y una próxima acción. Los responsables desconocidos deben quedar explícitamente sin resolver. El formato y esquema canónicos del archivo son decisiones de implementación que se deben registrar antes de desarrollar el issue #9.

## Contrato de handoff

Cada handoff de sesión registra:

- etapa/gate activos y tarea acotada;
- trabajo completado y artefactos modificados;
- evidencia y referencias a fuentes, con sus límites;
- decisiones tomadas y su fuente/autoridad;
- bloqueos o preguntas sin resolver;
- una próxima acción, su resultado esperado y el responsable de decisión cuando corresponda.

Un handoff describe progreso; no aprueba el trabajo. La reanudación lee el registro, informa su estado y continúa únicamente dentro de la autoridad registrada.

## Comandos y etapas de entrega

El script del starter sin dependencias externas, `python3 starter/field.py`, ya ofrece `init`, `status`, `resume` y `handoff`. El comando empaquetado `field` y la operación `validate` siguen planificados para los issues #11 y #5.

El registro actual de sesión es `.field/session.json`, con esquema propuesto versión `0.1`; `.field/session-handoff.md` agrega entradas de handoff legibles por personas. La CLI inicializa sin sobrescribir, muestra el estado, resume el último estado y registra un handoff. Estas operaciones locales no llaman a APIs de modelos ni aprueban trabajo. El esquema puede cambiar antes de su revisión.

Mantener los adaptadores y comandos independientes del proveedor. Agregar actualización/desinstalación y soporte opcional de planificador/evaluador cuando estén definidos el ciclo central y la propiedad de los archivos.

## Contratos e issues relacionados

- [Etapas y gates](../../contracts/stages.json)
- [Contrato de artefactos](../../contracts/artifacts.json)
- [Starter y selección de agente](../../starter/README.es.md)
- [Issue #5 — validación determinística](https://github.com/Modern-Ash/field/issues/5)
- [Issue #6 — generación del workspace](https://github.com/Modern-Ash/field/issues/6)
- [Issue #7 — comportamiento del coordinador](https://github.com/Modern-Ash/field/issues/7)
- [Issue #9 — ciclo durable de sesión](https://github.com/Modern-Ash/field/issues/9)
- [Issue #11 — instalador e integración nativa](https://github.com/Modern-Ash/field/issues/11)
- [English version](../en/harness.md)
