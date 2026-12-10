# Método F.I.E.L.D. — cinco etapas

<!-- language-link -->
[English](../en/method.md)

F.I.E.L.D. sigue un **recorrido predeterminado de cinco etapas**. Es modular, no una cascada obligatoria: vuelve a una etapa cuando cambia la evidencia u omítela solo si existe evidencia de salida y se registra el motivo.

| Etapa | Nombre | Gate de salida |
|---|---|---|
| **1 de 5 · F** | Frame the mission / Enmarcar la misión | **G0 · Encaje de misión** |
| **2 de 5 · I** | Investigate the work / Investigar el trabajo | **G1 · Suficiencia de realidad** |
| **3 de 5 · E** | Engineer the intervention / Diseñar la intervención | **G2 · Listo para construir** |
| **4 de 5 · L** | Launch a bounded loop / Lanzar un ciclo acotado | **G3 · Decisión del piloto** |
| **5 de 5 · D** | Deliver, operate and learn / Entregar, operar y aprender | **G4 · Aceptación operativa** |

## Etapa 1 de 5 — F · Enmarcar la misión

Aclarar prioridad del negocio, problema de trabajo, resultado esperado, operadores afectados, responsable de decisión e hipótesis de oportunidad. Comparar impacto, esfuerzo y confianza; ordenar hasta tres oportunidades como First, Next y Later.

**Artefactos:** `mission-brief`, `stakeholder-decision-map`, `opportunity-portfolio`, `value-hypothesis`.

**G0:** son visibles una oportunidad específica, responsable del negocio o brecha de propiedad explícita, alcance acotado y pregunta que pueda responder la evidencia.

## Etapa 2 de 5 — I · Investigar el trabajo

Reconstruir el trabajo real con operadores: disparador, entradas, pasos, handoffs, excepciones, fricción, juicio humano, sistemas, datos y línea base. Clasificar la evidencia según el nivel más alto que respalde.

**Artefactos:** `operational-reality-map`, `workflow-baseline`, `evidence-ledger`, `system-data-terrain`.

**G1:** las afirmaciones del workflow tienen respaldo de operadores; la línea base y sus límites están visibles; dependencias y brechas de evidencia están registradas.

## Etapa 3 de 5 — E · Diseñar la intervención

Diseñar desde el resultado y el workflow observados. Definir responsabilidades IA/personas, salvaguardas, permisos, requisitos, arquitectura, evaluaciones representativas y condiciones de readiness.

**Artefactos:** `system-problem-frame`, `ai-human-boundary`, `state-action-evidence-model`, `governance-risk-overlay`, `architecture-decision-record`, `eval-pack`, `poc-acceptance-contract`.

**G2:** alcance, responsables, salvaguardas, pruebas, criterios de aceptación, evidencia requerida y decisiones abiertas están explícitos. Readiness no es autorización para desplegar.

## Etapa 4 de 5 — L · Lanzar un ciclo acotado

Construir y evaluar el workflow autorizado más pequeño. Mantener revisión humana, registrar señales de operadores, diagnosticar barreras de adopción, planear soporte y comparar resultados con la línea base.

**Artefactos:** `minimum-viable-loop`, `case-replay-pack`, `evaluation-results`, `field-signal-log`, `adoption-plan`, `pilot-decision`.

**G3:** el propietario del workflow revisa evidencia y recomienda Revise, Pause, Stop, Continue dentro de la autoridad vigente, o solicita aprobación separada para Expand.

## Etapa 5 de 5 — D · Entregar, operar y aprender

Preparar propiedad operativa, monitoreo, incidentes, reversión, soporte, mantenimiento y transferencia. Registrar aprendizaje reutilizable respetando los límites de uso.

**Artefactos:** `production-readiness-review`, `day-2-operations-plan`, `runbook`, `handoff-record`, `expansion-roadmap`, `asset-distillation-log`.

**G4:** el responsable operativo receptor acepta responsabilidades, rutas de soporte, monitoreo, mantenimiento y condiciones abiertas.

## Regla de handoff

Cada transición registra disparador, entradas y límites de evidencia, destinatario, próxima acción y autoridad de decisión. Coordinar no equivale a aprobar; recomendar no equivale a autorizar.

Para el procedimiento detallado, roles y ejemplos, consulta el [playbook operativo de principio a fin](guides/playbook-fin-a-fin.md). Para el mapa de entradas/salidas por artefacto, consulta el [flujo de artefactos](flujo-artefactos.md).
