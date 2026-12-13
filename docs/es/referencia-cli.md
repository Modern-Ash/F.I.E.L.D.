# Referencia de la CLI

<!-- language-link -->
[English](../en/cli-reference.md)

Comandos de la CLI `field` en v0.2.0. Para un recorrido completo, ver [tu primer engagement](guides/primer-engagement.md). `field COMANDO --help` muestra las mismas opciones.

## Reglas comunes

- El argumento workspace es opcional en todos los comandos que lo tienen; por defecto es el directorio actual.
- Los comandos trabajan sobre archivos locales. No llaman APIs de modelos ni usan la red.
- La CLI registra los nombres que recibe. No puede verificar identidad ni autoridad.
- Los mensajes usan el idioma del workspace; los errores son bilingües.

| Código de salida | Significado |
|---|---|
| `0` | El comando terminó. No significa que el trabajo esté aprobado |
| `1` | El comando se ejecutó y encontró algo para corregir: faltantes en `check`, archivos faltantes en `doctor`, contexto faltante en `resume` o errores en `validate` |
| `2` | El comando no pudo ejecutarse: opciones incorrectas, no es un workspace, o hay un archivo inválido o en conflicto. El mensaje sale por la salida de error |

## Resumen

| Comando | Dónde escribe |
|---|---|
| [`init`](#field-init) | Un workspace nuevo |
| [`upgrade`](#field-upgrade) | Archivos del engine, `.field/manifest.json`, `.field/backups/` |
| [`status`](#field-status) | No escribe |
| [`resume`](#field-resume) | No escribe |
| [`doctor`](#field-doctor) | No escribe |
| [`artifact`](#field-artifact) | `.field/artifacts/ID.md` |
| [`check`](#field-check) | No escribe |
| [`confirm`](#field-confirm) | `.field/session.json`, `.field/confirmations.md` |
| [`skip`](#field-skip) | `.field/session.json`, `.field/decisions.md` |
| [`gate`](#field-gate) | `.field/session.json`, `.field/session-handoff.md`, `.field/decisions.md` |
| [`handoff`](#field-handoff) | `.field/session.json`, `.field/session-handoff.md` |
| [`evaluate`](#field-evaluate) | `.field/evaluations/` |
| [`validate`](#field-validate) | No escribe |

`field --version` muestra la versión instalada.

## Workspace

### `field init`

```text
field init [destino] [--runtime ID] [--lang en|es] [--name NOMBRE]
```

Crea un workspace. Pregunta las opciones que no indiques; con las tres opciones no pregunta nada, y sin `destino` crea un directorio con el nombre del engagement.

| Opción | Valores |
|---|---|
| `--runtime` | `codex`, `claude-code`, `opencode`, `cursor`, `copilot`, `gemini-cli`, `generic` |
| `--lang` | `en`, `es` |
| `--name` | Nombre del engagement |

No sobrescribe archivos. Ver [desplegar en un proyecto existente](instalacion.md#desplegar-en-un-proyecto-existente). En un directorio que ya es un workspace se detiene e indica usar `field upgrade`.

### `field upgrade`

```text
field upgrade [workspace] [--dry-run]
```

Lleva los archivos del engine a la versión de la CLI instalada. `--dry-run` solo lista los cambios. También vuelve a crear los archivos del engine borrados, aunque la versión sea la misma. Nunca toca los registros del engagement. Ver [actualizar un workspace](instalacion.md#actualizar-un-workspace).

### `field doctor`

```text
field doctor [workspace]
```

Muestra la versión, el runtime y el idioma del workspace, y revisa que existan los archivos administrados. No revisa su contenido ni si el agente los lee.

## Sesión

### `field status`

```text
field status [workspace]
```

Muestra la etapa, el gate, el estado, la tarea, los responsables, la próxima acción y los bloqueos registrados.

### `field resume`

```text
field resume [workspace]
```

Muestra el estado más el contexto del engagement, la última decisión y evidencia registradas, el último handoff y la lista de artefactos con sus confirmaciones. Avisa si hay artefactos modificados o borrados desde el último handoff, y si se editó el registro de handoffs.

### `field handoff`

```text
field handoff [workspace] --next-action TEXTO [opciones]
```

Registra el cierre de una sesión de trabajo y actualiza el estado.

| Opción | Significado | Si no la indicás |
|---|---|---|
| `--next-action` | Una próxima acción | Obligatoria |
| `--task` | Tarea acotada | Conserva la tarea activa; obligatoria si no hay ninguna |
| `--stage` | `F`, `I`, `E`, `L` o `D` | Conserva la etapa actual |
| `--gate` | Identificador del gate, por ejemplo `G1` | Conserva el gate actual |
| `--status` | `not_started`, `in_progress`, `blocked`, `waiting_for_human`, `handed_off`, `done` | `handed_off` |
| `--task-owner`, `--decision-owner` | Personas responsables | Conserva las registradas |
| `--artifact` | ID del artefacto; guarda una huella de su archivo | Ninguno |
| `--completed`, `--changed-file`, `--evidence`, `--decision`, `--blocker`, `--check` | Entradas del registro | Ninguna |

Las opciones de las dos últimas filas se pueden repetir.

- `--stage` no cambia el gate. Al cambiar de etapa, indicá los dos.
- `done` necesita al menos un `--completed`.
- Usá `waiting_for_human` con `--decision-owner` cuando lo siguiente es la decisión de una persona.
- Pasar un gate sin un `go` registrado genera un aviso; el handoff se registra igual.
- `--decision` solo agrega texto al handoff. Para registrar la decisión de un gate, usá `field gate`.

Los estados se describen en el [modelo de estado](harness.md#modelo-de-estado).

## Artefactos y decisiones

### `field artifact`

```text
field artifact ID [workspace]
```

Crea `.field/artifacts/ID.md` desde su plantilla y muestra la ruta. No sobrescribe un artefacto existente. Los IDs están en el [catálogo de plantillas](../../templates/es/index.md).

### `field check`

```text
field check [workspace] [--stage F|I|E|L|D]
```

Lista los artefactos de una etapa, por defecto la activa, con uno de estos resultados:

| Resultado | Significado |
|---|---|
| `falta` | El archivo no existe |
| `omitido por NOMBRE: MOTIVO` | El archivo no existe y esa persona acordó no escribirlo. No es un faltante |
| `con campos de la plantilla sin completar` | Alguna línea de la plantilla sigue sin cambios |
| `completado; sin confirmar` | No quedan líneas de la plantilla y nadie lo confirmó |
| `completado; confirmado por NOMBRE` | Esa persona confirmó el contenido actual |
| `completado; modificado desde la confirmación de NOMBRE` | El contenido cambió después de la confirmación |

También muestra la decisión del gate, si existe. Si un artefacto cambió después de un `go`, quien decidió debe decir si la decisión sigue valiendo o si hay que repetir el gate. Solo revisa la estructura, así que un artefacto completado puede estar equivocado.

### `field confirm`

```text
field confirm ID|handoff [workspace] --by NOMBRE [--note TEXTO]
```

Registra que una persona confirmó el contenido actual de un artefacto. Con `handoff` como ID, registra que recibió el último handoff. Rechaza un artefacto que falta o tiene campos de la plantilla sin completar. `--note` puede contener el rol, la fuente o una condición.

### `field skip`

```text
field skip ID [workspace] --by NOMBRE --reason TEXTO
```

Registra que una persona acordó no escribir un artefacto. Después, `field check` lo muestra como omitido y el gate lo lista aparte de los faltantes. Rechaza un artefacto cuyo archivo existe. Crear el archivo con `field artifact`, o confirmar uno escrito a mano, termina la omisión.

### `field gate`

```text
field gate G0|G1|G2|G3|G4 [workspace] --decision go|revise|stop --owner NOMBRE --rationale TEXTO [--evidence REF]
```

Registra una decisión que una persona ya tomó. `--evidence` se puede repetir.

| Decisión | Estado nuevo |
|---|---|
| `go` | Etapa y gate siguientes, `handed_off`. En G4: `done` |
| `revise` | La etapa de ese gate, `in_progress` |
| `stop` | La etapa de ese gate, `blocked` |

Junto con la decisión registra los artefactos faltantes, incompletos y sin confirmar, los omitidos, y una huella de cada uno de los existentes. Los faltantes no la impiden. Después de un `go`, el responsable de decisión queda vacío hasta que se conozca el siguiente. Si el gate ya tenía un `go` y el trabajo avanzó, registrar `go` otra vez renueva la decisión y deja la sesión donde está.

### `field evaluate`

```text
field evaluate PAQUETE.json [--workspace RUTA] [--previous RUTA]
```

Revisa un paquete de evaluación y guarda un registro con una recomendación: `Continue`, `Revise`, `Pause` o `Stop`. El código de salida es `0` con cualquier recomendación. La ruta del paquete es relativa al directorio actual; la ruta del artefacto dentro del paquete es relativa al workspace. Ver [evaluación basada en evidencia](evaluacion.md).

## Repositorio

### `field validate`

```text
field validate [raíz]
```

Para quienes contribuyen. Revisa un checkout del código de F.I.E.L.D., no un workspace. Con la CLI instalada, indicá la ruta del checkout; desde el checkout, ejecutá `python3 starter/field.py validate`. Ver [validación del repositorio](validacion.md).
