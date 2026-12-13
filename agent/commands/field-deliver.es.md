---
name: field-deliver
description: "Etapa D de F.I.E.L.D.: preparar la operación, el soporte y la transferencia a quien va a operar el resultado, y preparar el gate G4. Úsalo después de la decisión del piloto o para revisar la transferencia."
---

# field-deliver — Entregar, operar y aprender

**Entrada:** Un `go` de G3, además de `pilot-decision`, `evaluation-results`, `field-signal-log`, `minimum-viable-loop` y `governance-risk-overlay`. Lee los que existan. Si falta una entrada que no fue omitida, o el gate anterior no tiene un `go`, dile al usuario qué queda sin respaldo y pregúntale si quiere continuar.

Sigue el "Ciclo de trabajo de una etapa" de `.field/coordinator.md`. En esta etapa:

- **Pregunta primero** si el usuario no dijo quién lo va a operar, quién da soporte o cuándo hay que apagarlo.
- **Redacta un artefacto por turno**, en este orden salvo que el usuario pida otro:
   - `production-readiness-review`: confiabilidad, seguridad, datos, soporte y vuelta atrás, con evidencia y aprobadores identificados.
   - `day-2-operations-plan`: responsable, señales a monitorear, ritmo de revisión, mantenimiento y criterios de retiro.
   - `runbook`: operación normal, controles humanos, fallas, recuperación y contactos.
   - `handoff-record`: qué se transfiere, límites conocidos, vía de soporte y la aceptación explícita de quien lo recibe.
   - `expansion-roadmap`: posibles próximos alcances con la evidencia que necesita cada uno. Las fechas y el alcance sin aprobar quedan como Propuesta (Proposal).
   - `asset-distillation-log`: qué se puede reutilizar, con su origen y permiso.
- **Límite:** No despliegues, no otorgues accesos ni aceptes la transferencia en nombre de nadie.
- **Salida:** G4 necesita la aceptación explícita, por parte de quien lo va a operar, de responsabilidades, soporte, monitoreo, mantenimiento y condiciones abiertas. No lo decidas: usa `field-gate` con la persona que decide. Después de un `go`, el engagement está terminado; un alcance nuevo empieza otra vez con `field-frame`.
- **Vuelve** a la etapa L cuando la operación muestra una falla o un riesgo que no se probó. Acuérdalo con el usuario y registra un handoff con `--stage L --gate G3`.

[English](field-deliver.en.md)
