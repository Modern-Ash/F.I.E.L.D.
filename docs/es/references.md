# Referencias de diseño y atribución

FIELD es un proyecto independiente, sin afiliación ni respaldo de las fuentes siguientes. Adapta conceptos y ejemplos públicos; no reclama su código, nombres ni métodos.

## Artículos de investigación de Anthropic

- Justin Young, Anthropic, [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents). Conceptos relevantes: inicializador, lista de trabajo priorizada, sesiones incrementales, notas persistentes, handoff limpio y verificación. FIELD los traduce en inicialización del engagement, registros .field, próximas acciones acotadas y finalización basada en evidencia.
- Prithvi Rajasekaran, Anthropic, [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps). Conceptos relevantes: planificación, división del trabajo cuando conviene, handoffs estructurados, evaluación independiente cuando aporta valor y simplificación midiendo un cambio a la vez. FIELD trata orquestación y evaluación como complejidad opcional guiada por evidencia.

Son artículos de investigación de Anthropic, no papers académicos revisados por pares.

## Inspiraciones de práctica FDE

- [FDEOps](https://github.com/suboss87/FDEOps): skills modulares por tarea, coordinador, memoria persistente del cliente, artefactos trazables y uso solo del proceso que el engagement necesita.
- [Applied AI Operator OS](https://github.com/dlxeva/fde-operator-os): contratos de etapas/artefactos, gates, evaluaciones representativas, preparación productiva, ciclos de control y destilación de activos.

FIELD adapta estas ideas a su propio método bilingüe y starter. No es una reimplementación de ninguno de esos repositorios.

## Referencias para configurar agentes

- [Guía de instrucciones de Codex](https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide)
- [Instrucciones de OpenCode](https://opencode.ai/docs/instructions)
- [Instrucciones personalizadas de GitHub Copilot](https://docs.github.com/en/copilot/reference/custom-instructions-support)
- [Buenas prácticas de agentes de Cursor](https://cursor.com/blog/agent-best-practices)
- [Archivos de contexto de Gemini CLI](https://geminicli.com/docs/cli/gemini-md/)

Verificar convenciones del proveedor al modificar adaptadores. Distinguir el runtime del agente del modelo/proveedor que utiliza.
