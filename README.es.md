# F.I.E.L.D.

**Forward-deployed Implementation, Engineering, Learning & Delivery**

Un harness por etapas para llevar una oportunidad de IA desde un problema operativo real hasta un workflow probado, respaldado por evidencia y con responsables humanos identificados.

F.I.E.L.D. incluye una CLI, instrucciones de proyecto y archivos de agente por runtime, registros durables del engagement, plantillas de artefactos, handoffs y validación local. El agente elegido trabaja las etapas junto con el usuario; la CLI conserva el estado del proyecto en archivos.

## Las cinco etapas

| Etapa | Nombre | Resultado principal | Gate |
|---|---|---|---|
| **1 de 5 · F** | Frame the mission / Enmarcar la misión | Elegir prioridad, resultado, responsable y pregunta de evidencia | **G0 · Encaje de misión** |
| **2 de 5 · I** | Investigate the work / Investigar el trabajo | Mapear workflow real, línea base, evidencia y restricciones | **G1 · Suficiencia de realidad** |
| **3 de 5 · E** | Engineer the intervention / Diseñar la intervención | Definir límites IA/personas, salvaguardas, requisitos y pruebas | **G2 · Listo para construir** |
| **4 de 5 · L** | Launch a bounded loop / Lanzar un ciclo acotado | Ejecutar una prueba autorizada, apoyar usuarios y evaluar evidencia | **G3 · Decisión del piloto** |
| **5 de 5 · D** | Deliver, operate and learn / Entregar, operar y aprender | Transferir a un responsable operativo que acepte y mantenga el workflow | **G4 · Aceptación operativa** |

```mermaid
flowchart LR
    F["1/5 · F — Enmarcar"] --> I["2/5 · I — Investigar"]
    I --> E["3/5 · E — Diseñar"]
    E --> L["4/5 · L — Lanzar"]
    L --> D["5/5 · D — Entregar"]
```

Este es el recorrido predeterminado, no una cascada obligatoria. Se puede volver a una etapa si cambia la evidencia. Cada gate es una decisión humana, no una aprobación automática. Consulta el [método por etapas](docs/es/method.md) y el [playbook operativo detallado](docs/es/guides/playbook-fin-a-fin.md).

## Probar F.I.E.L.D.

Instalá la CLI una vez en tu computadora con uv:

```sh
uv tool install "git+https://github.com/Modern-Ash/F.I.E.L.D..git"
field --help
```

Inicializá el workspace donde vas a trabajar:

```sh
field init <ruta-del-workspace>
```

El asistente pregunta el idioma de la documentación y el runtime del agente. Después escribe allí el workflow, las plantillas, los registros y solo las instrucciones y skills nativas del runtime elegido. Para inicializar el directorio actual, ejecutá `field init .`.

Abrí el agente elegido desde el workspace generado. Su skill o instrucciones de F.I.E.L.D. lo dirigen al coordinador y a los registros .field. Empezá con una tarea acotada y contexto suministrado; el agente debería preguntar por las brechas esenciales, redactar el artefacto pertinente y preparar un handoff para revisar.

Para la configuración, detalles de cada runtime y procedimiento de smoke test, consulta la [guía del starter](starter/README.es.md), la [guía de instalación](docs/es/instalacion.md) y el [registro de pruebas manuales](docs/es/runtime-smoke-record.md).
## Qué hace el harness

- Crea un workspace localizado con instrucciones, plantillas, contratos, manifiesto y registros de sesión.
- Permite elegir una integración de runtime y genera archivos nativos documentados cuando están soportados.
- Conserva estado, decisiones, evidencia y handoffs en .field para retomar en una sesión nueva.
- Ofrece comandos locales para init, status, doctor, resume, handoff, evaluate y validate del repositorio.

## Qué no hace

- No elige ni configura el modelo/proveedor dentro del runtime seleccionado. Eso se configura en el agente elegido.
- No llama APIs de modelos, guarda credenciales, toma decisiones organizacionales ni aprueba artefactos.
- No completa automáticamente las cinco etapas. El usuario y el agente trabajan la tarea solicitada y revisan cada handoff.
- Un workspace generado completo o un smoke test aprobado no autorizan uso de datos, operación productiva ni aprobación organizacional.

## Explorar el proyecto

- [Método: etapas y gates](docs/es/method.md)
- [Playbook detallado: entradas, pasos, resultados, roles y handoffs](docs/es/guides/playbook-fin-a-fin.md)
- [Flujo de artefactos](docs/es/flujo-artefactos.md)
- [Plantillas de artefactos](templates/es/index.md)
- [Gobernanza y handoffs](docs/es/guides/gobernanza.md)
- [Planificación de adopción](docs/es/guides/adopcion.md)
- [Diseño y pruebas del workflow](docs/es/guides/diseno-entrega.md)
- [Arquitectura del harness](docs/es/harness.md)
- [Referencias de diseño](docs/es/references.md)
- [Ejemplo sintético de principio a fin](examples/synthetic-engagement/README.es.md)

## Estado actual

La CLI local y la generación del workspace están implementadas. Los contratos de etapas y artefactos siguen propuestos. La capacidad nativa por runtime se considera documentada solo cuando se revisó su formato; la compatibilidad queda como manual_smoke_required hasta revisar el comportamiento observado para ese runtime y versión. Consulta el [registro de pruebas](docs/es/runtime-smoke-record.md).

F.I.E.L.D. es independiente y no está afiliado ni cuenta con el respaldo de sus referencias de diseño.

## Licencia

F.I.E.L.D. se publica bajo la [licencia MIT](LICENSE). El curso OpenAI Academy AI Leadership es solo una fuente metodológica: su texto no se redistribuye aquí (ver [referencias de diseño](docs/es/references.md)).

El inglés es canónico. [Ver resumen en inglés](README.md) o la [documentación completa en español](docs/es/README.md).
