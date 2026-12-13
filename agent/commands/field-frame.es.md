---
name: field-frame
description: "Etapa F de F.I.E.L.D.: convertir una prioridad de negocio o un problema de trabajo en una misión enmarcada y preparar el gate G0. Úsalo para empezar un engagement o revisar su misión."
---

# field-frame — Enmarcar la misión

Toma como entrada inicial lo que el usuario escribió junto con este pedido. Si no hay nada, pide la prioridad de negocio y el problema de trabajo, y espera.

1. Ejecuta `field resume .` y sigue `.field/coordinator.md`. Lee `.field/mission.md` y los artefactos de la etapa F que ya existan. Si la etapa registrada no es F, avísale al usuario y confirma que quiere volver a Enmarcar.
2. **Pregunta antes de crear cualquier archivo.** Si la misión, el alcance, la persona responsable o la pregunta de evidencia dependen de algo que el usuario no dijo, responde con hasta cinco preguntas, solo aquellas cuya respuesta cambiaría alguno de esos puntos, y termina ahí tu turno. Hazlo aunque no tengas una herramienta para preguntar o la sesión no sea interactiva: tu respuesta es la forma de preguntar. No redactes con supuestos en su lugar. Omite las preguntas solo si el usuario ya las respondió o dijo que no tiene más respuestas; en ese caso escribe Sin resolver donde falte la respuesta. Ofrece valores propuestos y limita las rondas como indican los pasos 2 y 3 del "Ciclo de trabajo de una etapa" de `.field/coordinator.md`. Si se cumplen las condiciones del "Recorrido liviano" de ese archivo, ofrécelo aquí.
3. Redacta **un artefacto por turno**, en este orden salvo que el usuario pida otro o varios a la vez. Escribe en él las respuestas con su fuente. Créalo con `field artifact ID` si no existe; si existe, edítalo en el mismo archivo.
   - `mission-brief`: prioridad de negocio, operadores afectados, alcance acotado, resultado esperado, persona responsable y pregunta de evidencia.
   - `stakeholder-decision-map`: quién aporta, quién decide qué y cómo se escala.
   - `opportunity-portfolio`: candidatas comparadas por impacto, esfuerzo y confianza; tres como máximo, como First, Next y Later.
   - `value-hypothesis`: el cambio observable, su línea base y medida, y qué contaría como falla.
4. Redacta solo con información suministrada. Empieza por el trabajo; no supongas que la IA es la respuesta. Clasifica cada afirmación relevante como Hecho (Fact), Inferencia (Inference), Supuesto (Assumption), Propuesta (Proposal) o Sin resolver (Unresolved), y reemplaza cada indicación de la plantilla; escribe Sin resolver donde no se conozca la respuesta.
5. Muéstrale al usuario lo que escribiste y lo que sigue abierto. Pregunta quién lo confirma, ahora o una sola vez para toda la etapa antes del gate. Solo cuando esa persona confirme este contenido de forma explícita, ejecuta `field confirm ID . --by "NOMBRE" --note "ROL O FUENTE"`. Si no lo hace, déjalo sin confirmar y continúa cuando el usuario esté de acuerdo. Si un artefacto no corresponde, propón dejarlo afuera y, cuando una persona identificada esté de acuerdo, regístralo con `field skip`.
6. Ejecuta `field check .` e informa los faltantes. Solo revisa la estructura, así que compara también los artefactos entre sí: responsable, alcance y pregunta de evidencia deben coincidir.
7. Registra el handoff. Si la misión está lista para revisión, usa `--status waiting_for_human`, `--gate G0` y `--decision-owner` con la persona responsable cuando se conozca.

G0 necesita una oportunidad específica, una persona responsable del negocio o una brecha de responsabilidad explícita, un alcance acotado y una pregunta de evidencia que se pueda responder. No lo decidas. Próximo paso: `field-gate`, con la persona que decide.

[English](field-frame.en.md)
