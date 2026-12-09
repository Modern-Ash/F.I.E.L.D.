# Starter de F.I.E.L.D.

Desde un clon de F.I.E.L.D., ejecutá:

    python3 starter/field.py init

El asistente pregunta idioma (inglés predeterminado, español disponible), runtime de agente, nombre del engagement y destino. Crea un archivo nativo de instrucciones, FIELD.md, registros .field/, estado de sesión propuesto, manifiesto y todas las plantillas localizadas de artefactos y ceremonias en .field/templates/. Revisa todas las rutas antes de escribir y elimina los archivos creados si falla una escritura.

Destinos iniciales: Codex y OpenCode (AGENTS.md); Claude Code (CLAUDE.md); Cursor (.cursor/rules/field.mdc); GitHub Copilot (.github/copilot-instructions.md); Gemini CLI (GEMINI.md); genérico/manual (FIELD-AGENT-INSTRUCTIONS.md). Antes de afirmar compatibilidad, hace falta una prueba manual de humo para cada runtime.

Comandos locales de sesión:

    python3 starter/field.py status RUTA
    python3 starter/field.py resume RUTA
    python3 starter/field.py handoff RUTA --task "Mapear el workflow actual" --stage I --status handed_off --next-action "Revisar el mapa con el responsable del workflow"

Los handoffs se agregan a .field/session-handoff.md y actualizan .field/session.json. El workspace también incluye todas las plantillas de artefactos del contrato y el registro de ceremonia en el idioma elegido. Se pueden repetir --artifact, --check, --completed, --changed-file, --evidence, --decision y --blocker para agregar elementos. Estos comandos operan solo sobre archivos locales: no llaman APIs de modelos ni aprueban trabajo.

Acá elegís el runtime del agente. Configurá modelo y proveedor dentro de ese runtime. F.I.E.L.D. nunca solicita ni almacena claves de API.

Catálogos de plantillas: [English](../templates/en/index.md) · [Español](../templates/es/index.md).

Ver [guía en inglés](README.md) y [registro de agentes](agents.json).
