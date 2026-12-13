---
name: field-launch
description: "Etapa L de F.I.E.L.D.: ejecutar la prueba autorizada más chica, registrar sus resultados y preparar el gate G3. Úsalo cuando el diseño esté listo para probarse o para volver a probar."
---

# field-launch — Lanzar un ciclo acotado

**Entrada:** Un `go` de G2, además de `poc-acceptance-contract`, `ai-human-boundary`, `governance-risk-overlay`, `eval-pack` y `workflow-baseline`. Lee los que existan. Si falta una entrada que no fue omitida, o el gate anterior no tiene un `go`, dile al usuario qué queda sin respaldo y pregúntale si quiere continuar.

Sigue el "Ciclo de trabajo de una etapa" de `.field/coordinator.md`. En esta etapa:

- **Pregunta primero** si el usuario no dijo quién participa en la prueba, qué datos están permitidos o quién puede detenerla.
- **Redacta un artefacto por turno**, en este orden salvo que el usuario pida otro:
   - `minimum-viable-loop`: la prueba completa más chica, con revisión humana, excepciones, registro y vuelta atrás.
   - `case-replay-pack`: casos versionados con fuente y resultado esperado, solo con datos sintéticos o aprobados.
   - `evaluation-results`: el resultado observado para cada criterio, las fallas y los límites. Incluye solo pruebas que se ejecutaron.
   - `field-signal-log`: señales con fecha de quienes lo usan, con la observación separada de la interpretación.
   - `adoption-plan`: comportamiento buscado, barrera principal, apoyo y medidas.
   - `pilot-decision`: resultados frente a la línea base y los criterios de aceptación, y una recomendación. No es una aprobación.
- **Límite:** Respeta los usuarios, datos y límites del contrato de aceptación. Si se cumple una condición para detenerse, detén la prueba y avísale a su responsable.
- **Salida:** G3 necesita resultados comparados con la línea base y los criterios de aceptación, fallas y límites visibles, y una recomendación: Revise, Pause, Stop, Continue o Expand. Expandir requiere una aprobación aparte. No lo decidas: usa `field-gate` con la persona que decide. Después de un `go`, el procedimiento siguiente es `field-deliver`.
- **Vuelve** a la etapa E cuando un control falla por el diseño o una salvaguarda no funciona. Acuérdalo con el usuario y registra un handoff con `--stage E --gate G2`.

[English](field-launch.en.md)
