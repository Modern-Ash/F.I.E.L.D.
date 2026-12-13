---
name: field-investigate
description: "Etapa I de F.I.E.L.D.: reconstruir cómo se hace realmente el trabajo y qué evidencia existe, y preparar el gate G1. Úsalo después de enmarcar la misión o para revisar la evidencia."
---

# field-investigate — Investigar el trabajo

**Entrada:** Un `go` de G0, además de `mission-brief` y, si existen, `opportunity-portfolio`, `stakeholder-decision-map` y `value-hypothesis`. Lee los que existan. Si falta una entrada que no fue omitida, o el gate anterior no tiene un `go`, dile al usuario qué queda sin respaldo y pregúntale si quiere continuar.

Sigue el "Ciclo de trabajo de una etapa" de `.field/coordinator.md`. En esta etapa:

- **Pregunta primero** si el usuario no dijo quién hace el trabajo, dónde empieza y termina, o qué fuente muestra el desempeño actual.
- **Redacta un artefacto por turno**, en este orden salvo que el usuario pida otro:
   - `operational-reality-map`: disparador, pasos reales, handoffs, excepciones, fricción y juicio humano, según los describen quienes hacen el trabajo.
   - `workflow-baseline`: medida, unidad, período, fuente, método y muestra. Marca las estimaciones como estimaciones.
   - `evidence-ledger`: cada afirmación relevante con su fuente, tipo, confianza y límite.
   - `system-data-terrain`: sistemas, datos, límites de acceso y dependencias. No deduzcas políticas.
- **Límite:** Todavía no diseñes la solución ni presentes como hecho observado lo que contó una sola persona.
- **Salida:** G1 necesita afirmaciones sobre el trabajo respaldadas por quienes lo hacen, una línea base con límites visibles, y dependencias y brechas de evidencia registradas. No lo decidas: usa `field-gate` con la persona que decide. Después de un `go`, el procedimiento siguiente es `field-engineer`.
- **Vuelve** a la etapa F cuando la evidencia cambia la oportunidad, el alcance o la persona responsable. Acuérdalo con el usuario y registra un handoff con `--stage F --gate G0`.

[English](field-investigate.en.md)
