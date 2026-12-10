# F.I.E.L.D.

**Forward-deployed Implementation, Engineering, Learning & Delivery**

F.I.E.L.D. es el nombre estilizado del proyecto. En los textos usamos la forma con puntos para distinguirlo de la palabra común “field” (campo).

F.I.E.L.D. es un kit modular de delivery para equipos forward-deployed que trabajan desde un problema operativo real hasta un flujo de trabajo con IA medido y sostenible.

## Documentación

- [Instalar el comando](docs/es/instalacion.md)

El inglés es canónico; el español se mantiene en paralelo.

- [Documentación en español](docs/es/README.md)
- [English documentation](docs/en/README.md)
- [Resumen del proyecto en inglés](README.md)

## Starter

El starter interactivo pregunta el idioma de documentación y el runtime del agente, y luego crea un espacio F.I.E.L.D. con instrucciones para ese runtime y registros compartidos en .field/.

Ver [guía del starter](starter/README.es.md).

## Inspiraciones y atribución

F.I.E.L.D. es independiente. Adapta ideas de investigación publicada y ejemplos públicos:

- Anthropic, [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)
- Anthropic, [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps)
- [GitHub Spec Kit](https://github.com/github/spec-kit) por su inicialización de proyectos con CLI, elección de integración de agente y modelo de instalación/workflows reutilizables
- [FDEOps](https://github.com/suboss87/FDEOps)
- [Applied AI Operator OS](https://github.com/dlxeva/fde-operator-os)

Ver [referencias de diseño](docs/es/references.md) para la atribución y los conceptos adaptados. F.I.E.L.D. no está afiliado ni cuenta con el respaldo de esas fuentes.

## Estado

Scaffold funcional. La CLI local permite inicializar workspaces, consultar estado, ejecutar doctor, reanudar, registrar handoffs, evaluar evidencia y validar el repositorio. Los contratos de etapas y artefactos siguen siendo propuestas. Las entradas de instrucciones/reglas por runtime aún requieren pruebas manuales; el empaquetado nativo de skills/agentes se gestiona por separado.
