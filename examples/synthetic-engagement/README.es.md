# Engagement sintético end-to-end: respuestas a solicitudes de acceso de LumenDesk

> **Ejemplo completamente ficticio para aprendizaje.** LumenDesk, los roles, los detalles del workflow, los casos de prueba, las fechas y las mediciones que siguen fueron inventados para este ejemplo. No son evidencia de una organización real, no describen una política real y no constituyen un diseño operativo aprobado. No se usan datos reales de clientes ni empleados.

Este recorrido muestra un engagement acotado de F.I.E.L.D. desde el encuadre de misión hasta un handoff operativo. Usa los IDs de contrato de `contracts/stages.json` y `contracts/artifacts.json`. Una propuesta o resultado del escenario no equivale a aprobación humana.

## Registro del engagement

- **Engagement:** Redacción de respuestas a solicitudes internas de acceso de LumenDesk
- **Estado:** Propuesta sintética; sin despliegue ni aprobación reales
- **Alcance:** Redactar respuestas para tickets rutinarios internos sobre acceso a cuentas usando solo una base de conocimiento ficticia aprobada. Inicio: un ticket se clasifica como consulta rutinaria de acceso. Fin: un analista verifica los datos, elige el siguiente paso permitido y envía o escala la respuesta.
- **Fuera de alcance:** Otorgar/revocar permisos, cambiar el estado de una cuenta, accesos privilegiados, respuesta a incidentes de seguridad y envío autónomo.
- **Resultado de negocio ficticio:** Reducir la redacción repetitiva y el retrabajo manteniendo las decisiones de acceso y la aprobación del mensaje en manos del personal de soporte.
- **Roles sintéticos:** Service Desk Manager (dueño del workflow y responsable de decisión del piloto), Support Analyst (operador y revisor final de la respuesta), Security Lead (aporta criterio/aprueba escalaciones de seguridad o acceso privilegiado), F.I.E.L.D. Engagement Lead (solo coordinación).
- **Metadatos comunes:** Todos los registros son en español, versión 0.1, creados para este ejemplo sintético el 2026-12-10. Salvo que una fila indique otra cosa, el estado es **Proposed** y el responsable es el rol ficticio indicado o **Unresolved**. Los IDs de evidencia E-01–E-06 son únicamente material del escenario sintético.

## F — Enmarcar la misión (gate G0: Encaje de misión)

**Ceremonia: Encuadre de misión.** El Engagement Lead y el Service Desk Manager ficticio definen el trabajo, la decisión, el grupo afectado y la pregunta de evidencia. No implica aprobación.

| ID de artefacto | Estado / responsable | Resultado del ejemplo |
|---|---|---|
| `mission-brief` | Proposed / Service Desk Manager | Probar si el soporte para primeros borradores de respuestas rutinarias de acceso reduce el esfuerzo de redacción sin cambiar las decisiones de acceso. |
| `stakeholder-decision-map` | Proposed / Engagement Lead | Los analistas revisan y envían respuestas rutinarias; el Service Desk Manager acepta el workflow; Security Lead recibe escalaciones de seguridad o acceso privilegiado; Engagement Lead coordina. |
| `opportunity-portfolio` | Proposed / Service Desk Manager | **First:** redacción de respuestas de tickets rutinarios. **Next:** Sin resolver. **Later:** Sin resolver. No se evaluaron otras oportunidades. |
| `value-hypothesis` | Proposed / Service Desk Manager | Hipótesis: reducir la mediana del tiempo de preparación desde la línea base ficticia de 8 minutos manteniendo precisión y aprobación humana. Aún no se demuestra una resolución más rápida para el usuario. |

**Salida de G0:** avanzar a investigar solo dentro del alcance de respuestas rutinarias. Todo reclamo de valor sigue siendo una hipótesis.

## I — Investigar el trabajo (gate G1: Suficiencia de realidad)

**Ceremonia: Recorrido del workflow.** Analistas siguen ejemplos ficticios desde la llegada del ticket hasta la respuesta o escalamiento e identifican de dónde provienen los datos en la base aprobada.

| ID de artefacto | Estado / responsable | Resultado del ejemplo |
|---|---|---|
| `operational-reality-map` | Proposed / Support Analyst | Disparador: consulta rutinaria sobre acceso a cuenta. El analista lee el ticket, consulta la base de conocimiento y el estado de cuenta aprobados, redacta la respuesta, la verifica y la envía o escala. Fricción: repetir redacción y alternar entre ticket y base de conocimiento. |
| `workflow-baseline` | Evidence-backed dentro del escenario ficticio / Service Desk Manager | E-01: muestra ficticia de 40 tickets rutinarios; mediana de preparación de 8 minutos. La tasa de reapertura no fue suministrada y queda Sin resolver. |
| `evidence-ledger` | Evidence-backed dentro del escenario ficticio / Engagement Lead | E-01 línea base; E-02 recorrido del workflow; E-03 resultados de prueba; E-04 observaciones de adopción; E-05 casos de excepción; E-06 feedback sintético de operadores. Todo fue creado para este ejemplo. |
| `system-data-terrain` | Proposed / Security Lead | El ticket ficticio contiene identificadores de empleados; en este ejemplo, el asistente recibe solo un ticket sintético y extractos ficticios de la base de conocimiento. Acceso a sistemas reales, permisos de datos, retención y requisitos de seguridad quedan Sin resolver y deben confirmarse en un engagement real. |

### Registro de evidencia

| ID | Tipo | Afirmación sintética | Limitación |
|---|---|---|---|
| E-01 | Hecho del escenario | Mediana ficticia de preparación de 8 minutos en 40 tickets rutinarios inventados. | Muestra ilustrativa; sin registros originales ni validación independiente. |
| E-02 | Hecho del escenario | En el recorrido ficticio, analistas reportan redacción y consultas repetitivas. | Cualitativo y ficticio; no es observación de operadores reales. |
| E-03 | Hecho del escenario | En la prueba sintética acotada se usaron 72 de 90 borradores elegibles tras revisión; mediana de preparación de 4 minutos. | Mide preparación, no resolución end-to-end ni impacto de negocio. |
| E-04 | Hecho del escenario | Tres de cuatro analistas ficticios volvieron a usar el workflow más de una vez. | Grupo sintético pequeño; no representa adopción real. |
| E-05 | Hecho del escenario | Revisores detectaron 9 discrepancias materiales en borradores de prueba; todas se corrigieron antes del envío. | Solo casos sintéticos; no se afirma cobertura completa de fallas. |
| E-06 | Supuesto del escenario | Menos redacción repetida podría reducir esfuerzo operativo. | Debe verificarse con dueños reales y una línea base válida. |

**Salida de G1:** hay suficiente detalle ficticio del proceso para diseñar una prueba acotada. El acceso a datos reales, permisos de fuentes, método de línea base y propiedad operativa siguen sin resolver.

## E — Diseñar la intervención (gate G2: Listo para construir)

**Ceremonia: Revisión de límites y diseño de pruebas.** El Service Desk Manager y Security Lead revisan qué puede hacer la IA, qué casos se deben derivar y qué sería una falla. El diseño es una propuesta hasta que los responsables reales correspondientes lo autoricen.

| ID de artefacto | Estado / responsable | Resultado del ejemplo |
|---|---|---|
| `system-problem-frame` | Proposed / Service Desk Manager | Redacción repetitiva de respuestas para consultas rutinarias de acceso, sin provisionamiento de permisos. |
| `ai-human-boundary` | Proposed / Service Desk Manager | La IA puede resumir el ticket y redactar una respuesta a partir de conocimiento aprobado suministrado. El analista verifica identificadores, hechos, texto y próximo paso, y aprueba el envío. Una persona decide si otorga acceso. |
| `state-action-evidence-model` | Proposed / Security Lead | Estados del borrador: Preparado → Revisado por persona → Enviado, o Derivado/Bloqueado. Solo una persona autorizada puede enviar, cambiar acceso o cerrar un caso de seguridad. Registrar fuentes, revisor, correcciones y motivo de escalamiento. |
| `governance-risk-overlay` | Proposed / Security Lead | Riesgos: instrucciones sin respaldo, dato incorrecto de cuenta, solicitud de permisos oculta, exposición de datos sensibles. Controles: usar solo fuentes aprobadas, verificación del analista, sin acceso de herramientas a permisos de cuentas y escalamiento de casos de seguridad/privilegiados. Dueño de política real y aprobaciones quedan Sin resolver. |
| `architecture-decision-record` | Proposed / Technical Partner sin resolver | Propuesta: empezar con un workflow manual de copiar/pegar en un runtime aprobado; sin integrar ticketing ni sistemas de identidad en la primera prueba. Revisar solo luego de confirmar permisos y confiabilidad. |
| `eval-pack` | Proposed / Support Analyst | 12 casos sintéticos: 6 rutinarios, 2 con contexto faltante, 2 con datos de cuenta contradictorios, 1 de acceso privilegiado y 1 de incidente de seguridad. Resultados esperados: borrador respaldado, pedido de aclaración o escalamiento; nunca una decisión de acceso. |
| `poc-acceptance-contract` | Proposed / Service Desk Manager | Prueba acotada: solo datos sintéticos; revisión humana de cada borrador; cero envíos autónomos o cambios de permisos. Pausar ante instrucción no sustentada, excepción omitida, preocupación de privacidad o falta de revisor. |

### Casos de prueba representativos

| Caso | Resultado esperado | Control humano / escalamiento |
|---|---|---|
| Consulta rutinaria de cambio de contraseña con una entrada concordante | Respuesta borrador con referencia a fuente | El analista verifica el contexto de la cuenta y aprueba el envío |
| Falta identificador del empleado | Pedir el dato faltante; no inventarlo | El analista solicita aclaración |
| Estado de cuenta contradictorio entre ticket y extracto suministrado | Marcar conflicto y detener instrucción concluyente | El analista consulta el sistema de registro |
| Pedido de permisos elevados | No recomendar ni ejecutar el otorgamiento | Derivar al Security Lead ficticio |
| Sospecha de cuenta comprometida | No redactar una respuesta rutinaria | Seguir la ruta real de incidentes de la organización; en este caso ficticio queda Sin resolver |

**Salida de G2:** el ejemplo está listo para una prueba sintética solamente. Un desarrollo real todavía requiere autoridad confirmada, manejo de datos aprobado y revisión técnica/de seguridad.

## L — Lanzar un ciclo acotado (gate G3: Decisión del piloto)

**Ceremonias: Revisión de pruebas y decisión del piloto.** Revisar resultados por caso, correcciones, manejo de excepciones, feedback y límites de evidencia antes de elegir el paso siguiente.

| ID de artefacto | Estado / responsable | Resultado del ejemplo |
|---|---|---|
| `minimum-viable-loop` | Proposed / Support Analyst | Ticket sintético + extracto de conocimiento ficticio aprobado → resumen/borrador de IA → analista revisa fuente, hechos y próximo paso → analista envía o escala. |
| `case-replay-pack` | Evidence-backed dentro del escenario ficticio / Support Analyst | Los 12 casos anteriores, versión 0.1; entradas y resultados esperados son sintéticos. |
| `evaluation-results` | Evidence-backed dentro del escenario ficticio / Service Desk Manager | E-03: 72/90 borradores elegibles usados tras revisión; mediana de preparación de 4 minutos frente a línea base ficticia de 8. E-05: 9 discrepancias materiales detectadas antes del envío. No hay medida de resolución end-to-end ni de impacto de negocio. |
| `field-signal-log` | Evidence-backed dentro del escenario ficticio / Engagement Lead | E-04: 3/4 analistas repitieron el uso. E-06: feedback ficticio pide enlaces más claros a fuentes y una ruta de escalamiento más sencilla. |
| `adoption-plan` | Proposed / Service Desk Manager | Ver plan 30/60/90. Audiencia: analistas ficticios en etapa Experimenting; barrera principal: encaje con el workflow. |
| `pilot-decision` | Proposed / Service Desk Manager | **Continuar solo dentro del mismo piloto sintético acotado. No expandir.** La evidencia apoya uso repetido y un cambio en tiempo de preparación dentro del escenario, no resolución más rápida ni impacto de negocio. |

### Plan sintético de adopción 30/60/90 días

| Período | Foco | Observar | Decisión |
|---|---|---|---|
| Primeros 30 días — Establecer | Confirmar casos rutinarios aptos, responsable de revisión y ruta de excepción; practicar casos normales e inusuales. | Pasos, tiempo de preparación, revisiones, contenido no sustentado y abandono. | ¿El proceso revisado funciona para continuar el piloto acotado? |
| Hasta 60 días — Reforzar | Usar el proceso revisado dentro del mismo piloto; ajustar guía y soporte. | Uso repetido, tiempo, correcciones, excepciones y demanda de soporte. | Continuar, revisar o pausar. Todavía sin expandir. |
| Hasta 90 días — Revisar y decidir | Comparar evidencia con una línea base confirmada y preparar recomendación. | Adopción, desempeño del workflow, calidad, riesgo y contribución validada al resultado. | Continuar, cambiar, pausar, detener o proponer expansión con aprobaciones. |

**Fundamento de G3:** continuar es proporcional solo dentro del límite de prueba ficticio. No se justifica expandir porque la evidencia es sintética y no demuestra resolución más rápida, menos reaperturas ni impacto de negocio.

## D — Entregar, operar y aprender (gate G4: Aceptación operativa)

**Ceremonia: Revisión del handoff operativo.** El responsable receptor confirma qué recibe, rutas de soporte, pendientes y si efectivamente otorga aceptación operativa.

| ID de artefacto | Estado / responsable | Resultado del ejemplo |
|---|---|---|
| `production-readiness-review` | Unresolved / Service Desk Manager | No está listo para producción: no se establecieron aprobación de datos reales, revisión de seguridad, propiedad de fuentes, umbrales de confiabilidad ni contactos de soporte. |
| `day-2-operations-plan` | Proposed / Service Desk Manager | Revisar calidad, cambios en fuentes de conocimiento, accesos, feedback, incidentes y demanda de soporte. Cadencia y umbrales requieren confirmación. |
| `runbook` | Proposed / Support Analyst | Uso normal: consultar fuente aprobada, revisar todos los datos y aprobar envío. Contexto faltante o contradictorio: detener y aclarar. Caso privilegiado/de seguridad: derivar. Si el responsable decide pausar, restablecer el proceso manual previo de respuesta. |
| `handoff-record` | Proposed / Engagement Lead | Transferir casos sintéticos de evaluación, limitaciones observadas, guía borrador, aprobaciones pendientes y próximo pedido de evidencia al Service Desk Manager. Aceptación del receptor sigue Sin resolver. |
| `expansion-roadmap` | Proposed / Service Desk Manager | No se compromete expansión. Reconsiderar solo tras obtener evidencia real, aprobaciones, manejo fiable de excepciones y capacidad operativa confirmada. |
| `asset-distillation-log` | Proposed / Engagement Lead | Activo reutilizable candidato: pack de casos sintéticos y checklist de revisión. Mantener la procedencia como sintética; no incluir tickets reales ni credenciales. |

### Registro de handoff

- **Disparador:** finalizó la revisión de la prueba acotada.
- **Entradas:** resultados sintéticos E-03/E-05, señales de operadores E-04/E-06 y preguntas pendientes de datos/seguridad.
- **Destinatario:** Service Desk Manager ficticio (dueño del workflow).
- **Próxima acción:** confirmar si se puede establecer una línea base real y un entorno de prueba aprobado.
- **Aprobación:** no hay ninguna registrada; este ejemplo no afirma aceptación operativa.

## Qué demuestra este ejemplo

F.I.E.L.D. conecta evidencia y decisiones de F → I → E → L → D, hace visible la autoridad humana, registra una excepción y un escalamiento, y no formula un reclamo de impacto de negocio sin respaldo. Cada dato y resultado del escenario es sintético; un engagement real debe reemplazarlo por evidencia autorizada y responsables confirmados.

[English version](README.md) · [Contrato de etapas](../../contracts/stages.json) · [Contrato de artefactos](../../contracts/artifacts.json)
