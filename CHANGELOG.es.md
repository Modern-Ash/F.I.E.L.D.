# Registro de cambios

[English](CHANGELOG.md)

Cambios que van a notar quienes usan F.I.E.L.D. Para actualizar, ver la [guía de instalación](docs/es/instalacion.md#actualizar-y-desinstalar).

## Sin publicar

### Agregado

- `field skip` registra que una persona acordó no escribir un artefacto. `field check` y `field gate` dejan de contarlo como faltante.
- Procedimientos guiados para las demás etapas: `field-investigate`, `field-engineer`, `field-launch` y `field-deliver`. Todavía no tienen prueba manual con un runtime.
- Recorrido liviano (propuesto): un artefacto por etapa para trabajos de bajo riesgo que hace y decide una sola persona.

### Cambiado

- `field-gate` compara las reglas clave de cada artefacto con la fuente completa antes de pedir una decisión y ofrece el evaluador independiente. También hace una pregunta concreta e indica qué registrar cuando la persona no da un motivo.
- `field check` dice quién debe revisar un `go` cuando un artefacto cambió después. Registrar `go` otra vez en un gate que el trabajo ya pasó renueva la decisión sin hacer retroceder la sesión.
- Los procedimientos ofrecen valores propuestos con cada pregunta, dejan de preguntar después de dos rondas, piden una confirmación por etapa y definen cada regla en un solo artefacto.
- Plantillas: la sección "Preguntas específicas" ahora es "Contenido" e indica que se reemplace cada consigna.
- Ejecutá `field upgrade` para tener los procedimientos y plantillas nuevos en un workspace existente.

## 0.2.2 — 2026-12-13

### Cambiado

- Documentación: usar PyPI como vía de instalación predeterminada y corregir las indicaciones posteriores a la publicación, actualización y releases.

## 0.2.1 — 2026-12-13

### Agregado

- Distribución: sumar verificación optativa en TestPyPI y publicación en PyPI mediante GitHub Trusted Publishing.

### Cambiado

- Documentación: explicar la configuración e instalación desde PyPI en inglés y español.

## 0.2.0 — 2026-12-12

### Agregado

- Etapa F guiada: `field-frame` enmarca la misión y `field-gate` revisa cualquier gate con la persona que decide.
- `field artifact` crea un artefacto desde su plantilla y `field check` lista lo que falta en una etapa.
- `field gate` registra una decisión `go`, `revise` o `stop` con su responsable, motivo y faltantes.
- `field confirm` registra quién confirmó un artefacto o recibió un handoff. Después, F.I.E.L.D. avisa si el contenido cambia.
- `field upgrade` lleva los archivos nuevos del engine a un workspace existente sin tocar sus registros.
- `field init` acepta `--runtime`, `--lang` y `--name`, así que puede ejecutarse sin preguntas.

### Cambiado

- `field init` funciona en un proyecto que ya tiene `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` o `.github/copilot-instructions.md`: agrega un bloque marcado y conserva el resto.
- `field handoff` avisa cuando el trabajo pasa un gate sin un `go` registrado.

### Actualizar desde 0.1.0

Los workspaces creados con 0.1.0 siguen funcionando. Instalá la CLI nueva y después ejecutá `field upgrade --dry-run` y `field upgrade` en cada workspace para obtener las skills nuevas. `uv tool upgrade` no cambia la versión, porque la instalación queda fija en un tag.

## 0.1.0 — 2026-12-12

Primera release.

- CLI `field`: `init`, `status`, `resume`, `handoff`, `evaluate`, `doctor` y `validate`.
- Workspaces en inglés o español, con las cinco etapas, plantillas de artefactos, contratos y registros de sesión.
- Archivos de integración para Codex, Claude Code, OpenCode, Cursor, GitHub Copilot y Gemini CLI, más una opción genérica.
- Licencia MIT y releases de GitHub con checksums.

[Todas las releases](https://github.com/Modern-Ash/F.I.E.L.D./releases)
