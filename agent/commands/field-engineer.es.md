---
name: field-engineer
description: "Etapa E de F.I.E.L.D.: definir la intervención, sus límites, salvaguardas y pruebas, y preparar el gate G2. Úsalo cuando la evidencia sobre el trabajo sea suficiente o para revisar el diseño."
---

# field-engineer — Diseñar la intervención

**Entrada:** Un `go` de G1, además de `operational-reality-map`, `workflow-baseline`, `evidence-ledger` y `system-data-terrain`, y `stakeholder-decision-map` para los responsables. Lee los que existan. Si falta una entrada que no fue omitida, o el gate anterior no tiene un `go`, dile al usuario qué queda sin respaldo y pregúntale si quiere continuar.

Sigue el "Ciclo de trabajo de una etapa" de `.field/coordinator.md`. En esta etapa:

- **Pregunta primero** si el usuario no dijo qué no se debe automatizar nunca, qué riesgos necesitan responsable o qué resultado sería aceptable.
- **Redacta un artefacto por turno**, en este orden salvo que el usuario pida otro:
   - `system-problem-frame`: el problema acotado, a partir de la fricción observada. No empieces por una herramienta.
   - `ai-human-boundary`: en cada paso, qué hace la IA, qué revisa o hace una persona y qué no se debe automatizar nunca.
   - `state-action-evidence-model`: estados, acciones permitidas, permisos y la prueba que deja cada una.
   - `governance-risk-overlay`: riesgos, controles, responsables, escalamiento y condiciones para detenerse.
   - `architecture-decision-record`: opciones, ventajas y desventajas, y la decisión propuesta. No queda aceptada sin aprobación explícita.
   - `eval-pack`: casos normales y de excepción, comportamiento esperado, criterios y quién revisa.
   - `poc-acceptance-contract`: alcance de la prueba, datos permitidos, medidas de aceptación, condiciones para detenerse y responsables.
- **Límite:** No construyas nada antes del `go` de G2. Ese `go` no autoriza un despliegue.
- **Salida:** G2 necesita alcance, responsables, salvaguardas, casos de prueba, criterios de aceptación y decisiones abiertas explícitos. No lo decidas: usa `field-gate` con la persona que decide. Después de un `go`, el procedimiento siguiente es `field-launch`.
- **Vuelve** a la etapa I cuando el diseño depende de un dato del trabajo o de una fuente que nadie verificó. Acuérdalo con el usuario y registra un handoff con `--stage I --gate G1`.

[English](field-engineer.en.md)
