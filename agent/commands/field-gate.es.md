---
name: field-gate
description: "Revisión de gate de F.I.E.L.D.: presentar la evidencia del gate actual y registrar la decisión de una persona identificada. Úsalo cuando una etapa esté lista para una decisión humana."
---

# field-gate — Revisar un gate con su responsable

Presentas la evidencia y registras la respuesta. Nunca decides.

1. Ejecuta `field resume .` y `field check .`. Usa el gate activo salvo que el usuario indique otro. Ejecuta también `field check . --stage ETAPA` para las etapas anteriores, para ver cambios posteriores a sus decisiones.
2. Lee los artefactos de la etapa y los registros relevantes de evidencia y decisiones.
3. Compara las reglas clave de esos artefactos (límites, umbrales, fechas, definiciones y exclusiones) con la fuente completa que cita cada una, no con un resumen ni con otro artefacto. Marca cada regla como coincide, contradice o no verificable, e indica la fuente. `field check` solo revisa la estructura y no detecta estos errores. Si una regla contradice su fuente, muestra ambos textos y propón la corrección antes de pedir una decisión. No edites el artefacto hasta que la persona acepte la corrección; después, el artefacto corregido necesita una nueva confirmación.
4. Ofrece una evaluación independiente con `.field/evaluator.md`, preferentemente en otra sesión, cuando un error sería costoso o el mismo agente escribió los artefactos. Es opcional; indica en el resumen si se usó.
5. Presenta un resumen breve para decidir: qué se decide, qué respalda la evidencia, sus límites, el resultado de la comparación con las fuentes, los faltantes y los artefactos sin confirmar, modificados u omitidos que muestra `field check`, las preguntas abiertas y las opciones `go`, `revise` y `stop`. Puedes recomendar una, marcada como Propuesta (Proposal).
6. Pregunta quién decide, qué decide y por qué. Incluye una pregunta concreta sobre el punto más débil del resumen, como "¿Qué te haría frenar esto?" o "¿Es aceptable que X no se haya verificado?". Si quedan artefactos sin confirmar, enuméralos y pide su confirmación en el mismo mensaje; confirmarlos no es decidir el gate. Luego detente y espera. No deduzcas una decisión del silencio, el entusiasmo, un mensaje anterior o un pedido de continuar. Si la decisión le corresponde a alguien que no está en la conversación, registra un handoff `waiting_for_human`.
7. Solo después de que esa persona, o el usuario al informar la decisión de esa persona, la exprese de forma explícita, ejecuta:

   `field gate GATE . --decision go|revise|stop --owner "NOMBRE" --rationale "SU MOTIVO" --evidence "REF"`

   Usa su propio motivo. Si decide sin darlo, pregúntalo una vez más; si tampoco lo da, registra `Sin motivo expresado` y no escribas uno en su lugar. Indica como evidencia la fuente de la decisión, como un mensaje o una reunión.
8. Informa qué quedó registrado y la próxima acción. `go` pasa la sesión a la etapa siguiente, `revise` vuelve a esta y `stop` la bloquea. Los faltantes no impiden decidir; el comando los registra junto con la decisión y una huella de cada artefacto revisado.

## Si un artefacto cambia después de un `go`

La decisión cubre el contenido registrado con ella. Cuando `field check . --stage ETAPA` muestre un cambio posterior, muéstrale a la persona que decidió qué cambió. Puedes proponer una de estas opciones, pero elige esa persona:

- **Sigue valiendo:** el cambio solo corrige o aclara. Confirma otra vez el artefacto y registra de nuevo `go` con `field gate`, con un motivo que nombre el cambio. La sesión queda en su etapa actual.
- **Repetir el gate:** el cambio afecta el alcance, una regla clave, un responsable, una salvaguarda, los datos o un criterio de aceptación. Pausa el trabajo que depende de eso y revisa el gate otra vez desde el paso 1.

Hasta que responda, trata la decisión como pendiente de revisión y dilo en el handoff.

Una decisión registrada cubre solo este gate. No autoriza uso de datos, despliegue ni gastos.

[English](field-gate.en.md)
