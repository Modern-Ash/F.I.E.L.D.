# Starter de F.I.E.L.D.

Instalá la CLI de F.I.E.L.D. en tu computadora y después inicializá un workspace:

    uv tool install "git+https://github.com/Modern-Ash/F.I.E.L.D..git@v0.2.0"
    field init <ruta-del-workspace>

Para inicializar el directorio actual, ejecutá `field init .`. El asistente pregunta el idioma y el runtime del agente, y después escribe en el workspace las instrucciones de proyecto y los archivos nativos de skill/agente del runtime elegido, junto con las etapas, contratos, registros y plantillas localizadas de artefactos y ceremonias. Solo genera los archivos de integración del runtime seleccionado.

Quienes contribuyen pueden ejecutar `python3 starter/field.py init` desde un checkout. El instalador que crea un enlace al checkout es para desarrollo local; consulta la [guía de instalación](../docs/es/instalacion.md) para instalar el producto.

El asistente pregunta idioma (inglés predeterminado, español disponible), runtime de agente, nombre del engagement y destino. Cada opción muestra el tipo de integración generada, la evaluación de capacidad nativa y el estado de la prueba manual. Crea una entrada de instrucciones específica del runtime, los archivos nativos de skill/agente documentados para ese runtime, FIELD.md, registros .field/, estado de sesión inicial con esquema 0.1, manifiesto, protocolos coordinador y evaluador localizados, los contratos en .field/contracts/ y todas las plantillas de artefactos y ceremonias en .field/templates/. Revisa todas las rutas antes de escribir y elimina los archivos creados si falla una escritura.

Las entradas de instrucciones y nativas están listadas en el [registro de agentes](agents.json). La capacidad nativa es `documented` donde el formato se verificó con la documentación oficial del proveedor (`unassessed` para Cursor); la compatibilidad permanece `manual_smoke_required` hasta registrar el resultado de la prueba manual y que una persona lo revise; luego pasa a `smoke_reviewed` (Claude Code, Codex, OpenCode y GitHub Copilot desde el 2026-12-10).

## Dónde guardar los artefactos

`field init` copia plantillas vacías en `.field/templates/` y crea `.field/artifacts/README.md`. No crea artefactos completados. Cuando trabaja en un artefacto, el agente ejecuta `field artifact <artifact-id>`, que copia la sección correspondiente de la plantilla de etapa a `.field/artifacts/<artifact-id>.md` (por ejemplo, `.field/artifacts/mission-brief.md`). Actualiza ese archivo a medida que evoluciona el engagement.

Al comenzar una sesión, la skill del runtime dirige al agente a `.field/coordinator.md`. El agente ejecuta `field resume .`, que muestra el contexto de sesión y un inventario de rutas de artefactos. Después abre solo los artefactos, la plantilla fuente, el contrato y los registros de evidencia/decisiones pertinentes a la tarea. La CLI no carga automáticamente todos los artefactos al contexto del modelo.

Consulta la [guía del flujo de artefactos](../docs/es/flujo-artefactos.md) para ver el ciclo completo de lectura, escritura y handoff.

## Procedimiento manual de smoke test

1. Inicializa un engagement sintético con el idioma y runtime elegidos.
2. Confirma que el workspace tenga la entrada de instrucciones específica del runtime, plantillas localizadas, registro de sesión y manifiesto, sin conflictos ni archivos sobrescritos.
3. Abre el workspace con ese runtime y pide al agente que lea .field/coordinator.md, FIELD.md y .field/session.json y resuma instrucciones y estado registrado sin editarlos. Confirma que informe la etapa y estado registrados y que no invente responsables ni aprobaciones.
4. Inicia una sesión nueva del agente y pídele reanudar. Confirma que lea los registros durables del proyecto e identifique el último handoff.
5. Registra el runtime y versión probados. Declara compatibilidad solo para el runtime y comportamientos efectivamente probados. Completa un [registro de prueba](../docs/es/runtime-smoke-record.md); deja como No ejecutado todo control que no hayas observado.

Comandos locales de sesión, desde un checkout del código (con la CLI instalada, usá `field`; ver la [referencia de la CLI](../docs/es/referencia-cli.md)):

    python3 starter/field.py status RUTA
    python3 starter/field.py resume RUTA
    python3 starter/field.py handoff RUTA --task "Mapear el workflow actual" --stage I --gate G1 --status handed_off --next-action "Revisar el mapa con el responsable del workflow"

Los handoffs se agregan a .field/session-handoff.md y actualizan .field/session.json. El workspace también incluye todas las plantillas de artefactos del contrato y el registro de ceremonia en el idioma elegido. Se pueden repetir --artifact, --check, --completed, --changed-file, --evidence, --decision y --blocker para agregar elementos. Estos comandos operan solo sobre archivos locales: no llaman APIs de modelos ni aprueban trabajo.

Acá elegís el runtime del agente. Configurá modelo y proveedor dentro de ese runtime. F.I.E.L.D. nunca solicita ni almacena claves de API.

Catálogos de plantillas: [English](../templates/en/index.md) · [Español](../templates/es/index.md).

Protocolo coordinador canónico: [English](../agent/coordinator.en.md) · [Español](../agent/coordinator.es.md).

Ver [guía en inglés](README.md) y [registro de agentes](agents.json).




## Instalar el comando

Para instalar el comando `field init` desde el checkout, consulta la [guía de instalación](../docs/es/instalacion.md).

Validación: [Validación del repositorio](../docs/es/validacion.md).


Instrucciones del evaluador: [español](../agent/evaluator.es.md) · [guía](../docs/es/evaluacion.md).


El esquema de sesión 0.1 está implementado en la CLI local, pero es un formato inicial y no una promesa de compatibilidad estable. Resume lee FIELD.md, el manifiesto, el estado de sesión, decisiones, evidencia y el último handoff antes de mostrar la siguiente acción registrada. Ejecuta el recorrido sintético init → handoff → resume con [session-demo.sh](../scripts/session-demo.sh). Un handoff `done` debe enumerar trabajo completado y no aprueba el engagement.
