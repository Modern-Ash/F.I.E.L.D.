---
name: field-frame
description: "Etapa F de F.I.E.L.D.: convertir una prioridad de negocio o un problema de trabajo en una misión enmarcada y preparar el gate G0. Úsalo para empezar un engagement o revisar su misión."
---

# field-frame — Enmarcar la misión

Toma como entrada inicial lo que el usuario escribió junto con este pedido. Si no hay nada, pide la prioridad de negocio y el problema de trabajo, y espera.

1. Ejecuta `field resume .` y sigue `.field/coordinator.md`. Lee `.field/mission.md` y los artefactos de la etapa F que ya existan. Si la etapa registrada no es F, avísale al usuario y confirma que quiere volver a Enmarcar.
2. Trabaja un artefacto por vez, en este orden salvo que el usuario pida otro. Créalo con `field artifact ID` si no existe; si existe, edítalo en el mismo archivo.
   - `mission-brief`: prioridad de negocio, operadores afectados, alcance acotado, resultado esperado, persona responsable y pregunta de evidencia.
   - `stakeholder-decision-map`: quién aporta, quién decide qué y cómo se escala.
   - `opportunity-portfolio`: candidatas comparadas por impacto, esfuerzo y confianza; tres como máximo, como First, Next y Later.
   - `value-hypothesis`: el cambio observable, su línea base y medida, y qué contaría como falla.
3. Antes de redactar, haz hasta cinco preguntas juntas, solo aquellas cuya respuesta cambiaría la misión, el alcance, la persona responsable o la pregunta de evidencia. Espera las respuestas y escríbelas en el artefacto con su fuente.
4. Redacta solo con información suministrada. Empieza por el trabajo; no supongas que la IA es la respuesta. Clasifica cada afirmación relevante como Hecho (Fact), Inferencia (Inference), Supuesto (Assumption), Propuesta (Proposal) o Sin resolver (Unresolved), y reemplaza cada indicación de la plantilla; escribe Sin resolver donde no se conozca la respuesta.
5. Muéstrale al usuario lo que escribiste y lo que sigue abierto. Luego pregunta quién lo confirma. Solo cuando esa persona confirme este contenido de forma explícita, ejecuta `field confirm ID . --by "NOMBRE" --note "ROL O FUENTE"`. Si no lo hace, déjalo sin confirmar y continúa cuando el usuario esté de acuerdo. Un artefacto que no corresponde puede quedar afuera; explica por qué.
6. Ejecuta `field check .` e informa los faltantes. Solo revisa la estructura, así que compara también los artefactos entre sí: responsable, alcance y pregunta de evidencia deben coincidir.
7. Registra el handoff. Si la misión está lista para revisión, usa `--status waiting_for_human`, `--gate G0` y `--decision-owner` con la persona responsable cuando se conozca.

G0 necesita una oportunidad específica, una persona responsable del negocio o una brecha de responsabilidad explícita, un alcance acotado y una pregunta de evidencia que se pueda responder. No lo decidas. Próximo paso: `field-gate`, con la persona que decide.

[English](field-frame.en.md)
