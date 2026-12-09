# Starter de FIELD

Desde un clon de FIELD, ejecutá:

    python3 starter/field_init.py

El asistente pregunta idioma (inglés predeterminado, español disponible), runtime de agente, nombre del engagement y destino. Crea un archivo nativo de instrucciones, FIELD.md y un conjunto inicial de registros .field. No sobrescribe archivos existentes.

Destinos iniciales: Codex y OpenCode (AGENTS.md); Claude Code (CLAUDE.md); Cursor (.cursor/rules/field.mdc); GitHub Copilot (.github/copilot-instructions.md); Gemini CLI (GEMINI.md); genérico/manual (FIELD-AGENT-INSTRUCTIONS.md).

Acá elegís el runtime del agente. Configurá modelo y proveedor dentro de ese runtime. FIELD nunca solicita ni almacena claves de API.

Ver [guía en inglés](README.md) y [registro de agentes](agents.json).
