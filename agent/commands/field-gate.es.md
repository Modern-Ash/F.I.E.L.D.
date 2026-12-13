---
name: field-gate
description: "Revisión de gate de F.I.E.L.D.: presentar la evidencia del gate actual y registrar la decisión de una persona identificada. Úsalo cuando una etapa esté lista para una decisión humana."
---

# field-gate — Revisar un gate con su responsable

Presentas la evidencia y registras la respuesta. Nunca decides.

1. Ejecuta `field resume .` y `field check .`. Usa el gate activo salvo que el usuario indique otro.
2. Lee los artefactos de la etapa y los registros relevantes de evidencia y decisiones.
3. Compara las reglas clave de esos artefactos (límites, umbrales, fechas, definiciones y exclusiones) con la fuente completa que cita cada una, no con un resumen ni con otro artefacto. Marca cada regla como coincide, contradice o no verificable, e indica la fuente. `field check` solo revisa la estructura y no detecta estos errores. Si una regla contradice su fuente, muestra ambos textos y propón la corrección antes de pedir una decisión; un artefacto corregido necesita una nueva confirmación.
4. Ofrece una evaluación independiente con `.field/evaluator.md`, preferentemente en otra sesión, cuando un error sería costoso o el mismo agente escribió los artefactos. Es opcional; indica en el resumen si se usó.
5. Presenta un resumen breve para decidir: qué se decide, qué respalda la evidencia, sus límites, el resultado de la comparación con las fuentes, los faltantes y los artefactos sin confirmar, modificados u omitidos que muestra `field check`, las preguntas abiertas y las opciones `go`, `revise` y `stop`. Puedes recomendar una, marcada como Propuesta (Proposal).
6. Pregunta quién decide, qué decide y por qué. Luego detente y espera. No deduzcas una decisión del silencio, el entusiasmo, un mensaje anterior o un pedido de continuar. Si la decisión le corresponde a alguien que no está en la conversación, registra un handoff `waiting_for_human`.
7. Solo después de que esa persona, o el usuario al informar la decisión de esa persona, la exprese de forma explícita, ejecuta:

   `field gate GATE . --decision go|revise|stop --owner "NOMBRE" --rationale "SU MOTIVO" --evidence "REF"`

   Usa su propio motivo. Indica como evidencia la fuente de la decisión, como un mensaje o una reunión.
8. Informa qué quedó registrado y la próxima acción. `go` pasa la sesión a la etapa siguiente, `revise` vuelve a esta y `stop` la bloquea. Los faltantes no impiden decidir; el comando los registra junto con la decisión y una huella de cada artefacto revisado.

Una decisión registrada cubre solo este gate. No autoriza uso de datos, despliegue ni gastos.

[English](field-gate.en.md)
