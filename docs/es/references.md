# Referencias de diseño y atribución

<!-- language-link -->
[English](../en/references.md)


F.I.E.L.D. es un proyecto independiente, sin afiliación ni respaldo de las fuentes siguientes. Adapta conceptos y ejemplos públicos; no reclama su código, nombres ni métodos.

## Spec Kit como referencia de instalador y workflow

[GitHub Spec Kit](https://github.com/github/spec-kit) sirve como referencia para la forma de producto de F.I.E.L.D.: una CLI inicializa un proyecto, permite elegir una integración de agente e instala estructura, plantillas, scripts y archivos para el agente. Su documentación también separa la instalación desde terminal de las skills y workflows que ejecuta el agente.

Referencias upstream útiles:

- [Instalación y selección de integración de agente](https://github.com/github/spec-kit/blob/main/docs/installation.md)
- [Quickstart y proceso recomendado](https://github.com/github/spec-kit/blob/main/docs/quickstart.md)
- [Estructura del proyecto](https://github.com/github/spec-kit/blob/main/docs/overview/core.md)
- [Personalización con extensiones, presets y workflows](https://github.github.io/spec-kit/how-to/customization.html)
- [Descripción de workflows](https://github.github.io/spec-kit/workflows/overview.html)

F.I.E.L.D. adapta el flujo de instalación, selección de agente, assets locales al proyecto, scripts reutilizables y puntos explícitos de revisión. Las etapas y artefactos de F.I.E.L.D. se diseñan para trabajo de IA forward-deployed: enmarcar misión, descubrir la operación real, diseñar la intervención, lanzar un piloto acotado y entregar/operar. No copian el ciclo de especificación de funcionalidades de software de Spec Kit.

## Artículos de investigación de Anthropic

- Justin Young, Anthropic, [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents). Conceptos relevantes: inicializador, lista de trabajo priorizada, sesiones incrementales, notas persistentes, handoff limpio y verificación. F.I.E.L.D. los traduce en inicialización del engagement, registros .field, próximas acciones acotadas y finalización basada en evidencia.
- Prithvi Rajasekaran, Anthropic, [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps). Conceptos relevantes: planificación, división del trabajo cuando conviene, handoffs estructurados, evaluación independiente cuando aporta valor y simplificación midiendo un cambio a la vez. F.I.E.L.D. trata orquestación y evaluación como complejidad opcional guiada por evidencia.

Son artículos de investigación de Anthropic, no papers académicos revisados por pares.

## Inspiraciones de práctica FDE

- [FDEOps](https://github.com/suboss87/FDEOps): skills modulares por tarea, coordinador, memoria persistente del cliente, artefactos trazables y uso solo del proceso que el engagement necesita.
- [Applied AI Operator OS](https://github.com/dlxeva/fde-operator-os): contratos de etapas/artefactos, gates, evaluaciones representativas, preparación productiva, ciclos de control y destilación de activos.

F.I.E.L.D. adapta ideas de estos proyectos a su propio método bilingüe y starter. No es una reimplementación de esos repositorios.

## Referencias para configurar agentes

- [Guía de instrucciones de Codex](https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide)
- [Instrucciones de OpenCode](https://opencode.ai/docs/instructions)
- [Instrucciones personalizadas de GitHub Copilot](https://docs.github.com/en/copilot/reference/custom-instructions-support)
- [Buenas prácticas de agentes de Cursor](https://cursor.com/blog/agent-best-practices)
- [Archivos de contexto de Gemini CLI](https://geminicli.com/docs/cli/gemini-md/)

Verificar convenciones del proveedor al modificar adaptadores. Distinguir el runtime del agente del modelo/proveedor que utiliza.
