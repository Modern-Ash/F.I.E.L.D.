# Arquitectura del harness F.I.E.L.D.

**Estado: la CLI instalable y la generación del workspace están publicadas y se prueban en CI. El mantenedor revisó resultados de pruebas manuales de Claude Code, Codex, OpenCode y GitHub Copilot; los demás runtimes todavía las necesitan** (ver el [registro de prueba](runtime-smoke-record.md)). Los contratos de etapas y artefactos siguen siendo propuestas hasta que se revisen explícitamente.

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

El workspace dentro de `.field/` es la fuente durable del estado del engagement. La conversación con el agente es contexto temporal de trabajo. Una entrada de runtime dirige al agente a las instrucciones F.I.E.L.D. y los registros del workspace; debe ser delgada y no bifurcar el método.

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

El progreso de sesión es distinto del estado de un artefacto. La CLI local lee y escribe `.field/session.json` con la versión de esquema `0.1`. Este esquema implementado es un formato inicial; no es una promesa de compatibilidad estable ni fue revisado como contrato.

| Estado de sesión | Significado |
|---|---|
| `not_started` | No comenzó ninguna tarea acotada |
| `in_progress` | La tarea está en curso y aún no cumple sus criterios de verificación |
| `blocked` | No puede continuar por falta de una entrada, dependencia o condición |
| `waiting_for_human` | Se requiere una decisión, confirmación o aprobación humana identificada |
| `handed_off` | La sesión terminó con un handoff durable y una próxima acción |
| `done` | La tarea acotada cumplió sus verificaciones; esto no significa que el engagement o una aprobación humana estén completos |

Las decisiones de gate se guardan en `gate_decisions` dentro del registro de sesión y se agregan a `.field/decisions.md`. El campo es opcional, así que los workspaces creados con v0.1.0 siguen siendo legibles. Un gate hace avanzar la sesión pero no impone la secuencia: `field handoff` solo avisa cuando la etapa supera un gate sin un `go` registrado. La CLI registra quién decidió; no puede verificar su identidad ni su autoridad.

El registro de sesión guarda engagement/runtime e idioma, etapa/gate y tarea activos, responsables cuando se conocen, criterios de verificación, estado, evidencia y decisiones, bloqueos, archivos modificados, próxima acción e historial de handoffs. Los responsables desconocidos quedan explícitamente sin resolver.

## Contrato de handoff

Cada handoff de sesión registra:

- etapa/gate activos y tarea acotada;
- trabajo completado y artefactos modificados;
- evidencia y referencias a fuentes, con sus límites;
- decisiones tomadas y su fuente/autoridad;
- bloqueos o preguntas sin resolver;
- una próxima acción, su resultado esperado y el responsable de decisión cuando corresponda.

Un handoff describe progreso; no aprueba el trabajo. La reanudación lee el registro, informa su estado y continúa únicamente dentro de la autoridad registrada. Un handoff `done` debe enumerar el trabajo completado.

## Comandos y etapas de entrega

Instalá la CLI en la computadora con `uv tool install "git+https://github.com/Modern-Ash/F.I.E.L.D..git@v0.2.0"` y después ejecutá `field init <ruta-del-workspace>`. El inicializador escribe en ese workspace la entrada de instrucciones y las skills nativas soportadas por el runtime elegido. `./scripts/install.sh` queda para quienes contribuyen y registra un enlace simbólico al checkout; no es la ruta de instalación del producto. Consulta la [guía de instalación](instalacion.md) para ver el ciclo completo, el registro de runtimes, la actualización y la desinstalación.

La CLI local ofrece estos comandos; la [referencia de la CLI](referencia-cli.md) detalla sus opciones, archivos y códigos de salida:

| Comando | Propósito |
|---|---|
| `field init` | Elegir idioma/runtime y crear un workspace sin sobrescribir archivos |
| `field upgrade RUTA` | Renovar los archivos del engine; nunca tocar los registros del engagement |
| `field status RUTA` | Mostrar el estado durable de la sesión |
| `field doctor RUTA` | Revisar manifiesto, entrada seleccionada y archivos administrados |
| `field resume RUTA` | Leer contexto, decisiones, evidencia y último handoff sin cambiar el estado |
| `field handoff RUTA ...` | Agregar un handoff y actualizar el estado de sesión |
| `field artifact ID RUTA` | Crear un artefacto de trabajo desde su sección de plantilla, sin sobrescribir |
| `field check RUTA` | Listar artefactos faltantes o sin completar de una etapa; solo estructura |
| `field confirm ID RUTA --by NOMBRE` | Registrar que una persona confirmó un artefacto, o que recibió el último handoff con `handoff` como ID |
| `field skip ID RUTA --by NOMBRE --reason TEXTO` | Registrar que una persona acordó no escribir un artefacto |
| `field gate GATE RUTA ...` | Registrar una decisión go, revise o stop de una persona identificada, con los faltantes de ese momento |
| `field evaluate PAQUETE.json --workspace RUTA` | Registrar hallazgos de evaluación vinculados con evidencia, sin aprobar el trabajo |
| `field validate` | Revisar contratos, documentación bilingüe, enlaces y registro de runtimes |

Ejecuta `scripts/session-demo.sh` para el recorrido sintético inicializar → handoff → reanudar. Ejecuta `field validate` para controles determinísticos del repositorio. Estos comandos operan sobre archivos locales; no llaman a APIs de modelos ni deciden aprobaciones.

El registro de runtimes genera una entrada mediante archivo de instrucciones o regla de proyecto y, donde el proveedor lo documenta, un skill nativo `field` y un agente `field-evaluator`. Los formatos nativos se verificaron contra la documentación oficial (ver la [guía de instalación](instalacion.md#modos-de-integración-por-runtime)); Cursor queda solo con instrucciones hasta verificar su documentación. Todo archivo nativo apunta al mismo método y registros de `.field/`. Los archivos generados no certifican compatibilidad: un runtime pasa de `manual_smoke_required` a `smoke_reviewed` solo cuando una persona revisa una prueba registrada, y la afirmación cubre solo las versiones de ese registro.

## Límites para fallas, pausa, detención y reversión

- **Pausar** si falta contexto esencial, evidencia, acceso o una decisión humana requerida. Registrar el bloqueo y la condición necesaria para reanudar.
- **Detener** si un responsable rechaza el trabajo, no se puede cumplir una salvaguarda requerida o el alcance autorizado ya no aplica. Conservar el registro y no presentar el trabajo incompleto como exitoso.
- **Revisar** cuando la evidencia muestre una brecha corregible; registrar el hallazgo, el artefacto afectado y la verificación necesaria para otra revisión.
- **Revertir** es una decisión operativa humana. Si se introdujo un cambio al workflow, el responsable del workflow o técnico decide si debe restaurarse el proceso aprobado anterior y verifica el resultado. F.I.E.L.D. registra la decisión y la evidencia; la CLI local no despliega, revierte ni sobrescribe archivos automáticamente.
- Conservar registros previos e identificar archivos modificados para que un responsable pueda elegir una recuperación segura. No borrar trabajo del usuario para simular una reversión.

Estos son límites del harness, no una capacidad automatizada de reversión ni una política organizacional. Confirmar al responsable y el procedimiento de recuperación de cada engagement antes de depender de ellos.

## Contratos e issues relacionados

- [Etapas y gates](../../contracts/stages.json)
- [Contrato de artefactos](../../contracts/artifacts.json)
- [Starter y selección de agente](../../starter/README.es.md)
- [Guía de instalación](instalacion.md)
- [Evaluación basada en evidencia](evaluacion.md)
- [Validación del repositorio](validacion.md)
- [Protocolo del coordinador](../../agent/coordinator.es.md)
- [Issue #5 — validación determinística](https://github.com/Modern-Ash/F.I.E.L.D./issues/5)
- [Issue #6 — generación del workspace](https://github.com/Modern-Ash/F.I.E.L.D./issues/6)
- [Issue #7 — comportamiento del coordinador](https://github.com/Modern-Ash/F.I.E.L.D./issues/7)
- [Issue #9 — ciclo durable de sesión](https://github.com/Modern-Ash/F.I.E.L.D./issues/9)
- [Issue #10 — arquitectura del harness](https://github.com/Modern-Ash/F.I.E.L.D./issues/10)
- [Issue #11 — instalador e integración nativa](https://github.com/Modern-Ash/F.I.E.L.D./issues/11)
- [English version](../en/harness.md)
