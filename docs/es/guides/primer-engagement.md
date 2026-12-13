# Tu primer engagement, paso a paso

<!-- language-link -->
[English](../../en/guides/first-engagement.md)

Esta guía te lleva desde un proyecto vacío hasta una decisión de G0 registrada, y explica cómo seguir con las demás etapas. Trabajás en tu propio proyecto, no en el repositorio de F.I.E.L.D. Para saber qué significa cada etapa, consultá el [método](../method.md); para ver todas las opciones, la [referencia de la CLI](../referencia-cli.md).

Los nombres y salidas de abajo son sintéticos.

## Antes de empezar

- Instalá la CLI: ver la [guía de instalación](../instalacion.md).
- Instalá y configurá el agente que vas a usar. F.I.E.L.D. no administra su modelo ni sus credenciales.
- Averiguá quién puede decidir sobre este engagement. Si todavía no lo sabés, decilo: la brecha queda registrada como Unresolved.
- Verificá que tenés permiso para compartir la información que le das al agente.

## 1. Crear el workspace

Desde el directorio de tu proyecto:

```sh
field init . --runtime claude-code --lang es --name "Respuestas de mesa de ayuda"
field doctor
```

`field doctor` tiene que terminar con `Archivos faltantes: 0`. Los demás IDs de runtime están en la [referencia de la CLI](../referencia-cli.md#field-init). Sin opciones, `field init .` pregunta lo mismo. Commiteá los archivos nuevos en Git: F.I.E.L.D. conserva solo la versión actual de cada documento, y el historial lo guarda Git.

## 2. Enmarcar la misión con tu agente

Abrí el agente **en el directorio del workspace** y pedile `field-frame`, con lo que ya sabés:

> Usá field-frame. Los analistas de soporte tardan demasiado en escribir respuestas a consultas de acceso rutinarias. Ana Ejemplo dirige la mesa de ayuda.

En Claude Code podés escribir `/field-frame`. En un runtime sin skills nativas, pedile al agente que siga `.field/commands/field-frame.md`.

Vas a ver esta secuencia:

1. El agente hace hasta cinco preguntas y se detiene. Respondelas; "no sé" es una respuesta válida.
2. Redacta un artefacto, normalmente `mission-brief`, y muestra qué queda abierto.
3. Lo corregís o pedís el siguiente: `stakeholder-decision-map`, `opportunity-portfolio` y `value-hypothesis`.

Los documentos son archivos Markdown en `.field/artifacts/`. También podés editarlos vos.

## 3. Revisar y confirmar

En cualquier momento podés ver qué falta:

```console
$ field check
F — Enmarcar la misión | G0 — Encaje de misión
- mission-brief: completado; sin confirmar
- stakeholder-decision-map: falta
- opportunity-portfolio: falta
- value-hypothesis: falta
Sin decisión registrada para este gate.
Solo revisa la estructura: no evalúa el contenido ni aprueba.
```

Cuando la persona responsable leyó un artefacto y lo acepta, decíselo al agente de forma explícita, por ejemplo: "Ana Ejemplo confirma el mission brief." Entonces el agente lo registra. También podés hacerlo vos:

```sh
field confirm mission-brief --by "Ana Ejemplo" --note "Responsable de mesa de ayuda"
```

Si el archivo cambia después, `field check` muestra `modificado desde la confirmación` y el contenido nuevo necesita otra confirmación. Una confirmación es un registro, no una firma digital: ver [ciclo del documento y confirmación](../flujo-artefactos.md#ciclo-de-vida-y-confirmación-de-documentos).

## 4. Decidir el gate

Pedí `field-gate` (`/field-gate` en Claude Code). El agente compara las reglas clave con sus fuentes, presenta la evidencia, sus límites y los faltantes, y espera. La persona responsable responde con una decisión **y un motivo**:

> Ana Ejemplo decide go para G0, porque el alcance se limita a respuestas rutinarias y ella revisa cada mensaje.

| Decisión | Cuándo usarla | Qué pasa |
|---|---|---|
| `go` | La evidencia alcanza para continuar | La sesión avanza a la etapa siguiente |
| `revise` | Hay algo que se puede corregir en esta etapa | La sesión queda en esta etapa |
| `stop` | El trabajo no debe continuar | La sesión queda bloqueada hasta que la persona responsable decida otra cosa |

"Sigamos" no es una decisión, y el agente no debería registrarla como tal. Los faltantes no impiden un `go`: quedan registrados junto con él en `.field/decisions.md`.

## 5. Cerrar la sesión y retomar después

Antes de cerrar el agente, pedile que registre un handoff. Guarda lo hecho, lo que está bloqueado y una próxima acción.

En una sesión nueva, o cuando sigue otra persona:

```sh
field resume
```

Quien toma el trabajo puede registrar que lo recibió:

```sh
field confirm handoff --by "Luis Ejemplo"
```

Después abrí el agente y pedile: "Retomá el engagement F.I.E.L.D. y decime la próxima acción."

## 6. Seguir con las demás etapas

Cada etapa tiene su propio procedimiento guiado. Pedí **un artefacto por vez**. `field-gate` sirve para todos los gates.

| Etapa | Pedido de ejemplo | Gate |
|---|---|---|
| **I** Investigar | "Usá field-investigate. Redactá `operational-reality-map` a partir de estas notas de entrevistas." | G1 |
| **E** Diseñar | "Usá field-engineer. Redactá `ai-human-boundary` a partir del mapa de realidad confirmado." | G2 |
| **L** Lanzar | "Usá field-launch. Redactá `evaluation-results` con estos resultados de prueba y comparalos con la línea base." | G3 |
| **D** Entregar | "Usá field-deliver. Redactá `runbook` para el responsable operativo." | G4 |

En cada etapa repetí el mismo ciclo: redactar, revisar, confirmar, `field check`, `field-gate` y handoff. El [flujo de artefactos](../flujo-artefactos.md#mapa-por-etapa) enumera los artefactos de cada etapa y las entradas que necesitan, y el [playbook operativo](playbook-fin-a-fin.md) describe el trabajo en sí.

Podés volver a una etapa anterior si cambia la evidencia. Registralo con un handoff que indique la etapa y también su gate:

```sh
field handoff --stage I --gate G1 --status in_progress \
  --task "Repetir la línea base" --next-action "Reunir 20 tickets más"
```

## 7. Opcional: pedir una revisión independiente

Antes de un gate importante, pedí el agente `field-evaluator`, o pedile a otra sesión que siga `.field/evaluator.md`. Registra una recomendación en `.field/evaluations/`; nunca aprueba. Ver [evaluación basada en evidencia](../evaluacion.md).

## Preguntas frecuentes

**¿Tengo que producir todos los artefactos?** No. Dejá afuera lo que no aplica y registrá quién lo acordó y por qué: `field skip ID --by "Ana Ejemplo" --reason "..."`. Sin ese registro, `field check` lo muestra como faltante y el gate lo registra como tal.

**¿Hay un recorrido más corto?** Sí, propuesto para trabajos de bajo riesgo que hace y decide una sola persona, sin datos sensibles. Pedile al agente el recorrido liviano: las mismas etapas y gates, con un artefacto por etapa. Registra los demás con `field skip` cuando estés de acuerdo.

**¿Qué pasa si cambio un documento después de un `go`?** Quien decidió dice si la decisión sigue valiendo o si hay que repetir el gate. Si sigue valiendo, registrá `go` otra vez con el motivo; la sesión queda donde está.

**¿Pueden trabajar varias personas en el mismo workspace?** Sí, de a una, mediante Git y handoffs. F.I.E.L.D. no bloquea archivos ni combina sesiones simultáneas.

**¿Puedo usar dos agentes en un workspace?** `field init` instala los archivos de un solo runtime. Otro agente puede leer `.field/coordinator.md` si se lo pedís.

**¿Cómo obtengo una versión nueva de F.I.E.L.D.?** Actualizá la CLI y después ejecutá `field upgrade` en el workspace. Ver [actualizar un workspace](../instalacion.md#actualizar-un-workspace).

[Índice de guías](index.md) · [Ejemplo sintético de las cinco etapas](../../../examples/synthetic-engagement/README.es.md)
