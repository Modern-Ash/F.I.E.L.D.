# ADR 0001: Límites del harness F.I.E.L.D. y estado durable

<!-- language-link -->
[English](../../en/decisions/0001-harness-boundaries.md)


- **Estado:** Propuesta
- **Fecha:** 2026-12-09
- **Responsables de decisión:** Sin resolver
- **Relacionado:** [Arquitectura del harness](../harness.md), issues [#9](https://github.com/Modern-Ash/F.I.E.L.D./issues/9), [#10](https://github.com/Modern-Ash/F.I.E.L.D./issues/10), [#11](https://github.com/Modern-Ash/F.I.E.L.D./issues/11)

## Contexto

F.I.E.L.D. debe funcionar mediante el runtime de agente que elija el usuario y continuar entre sesiones nuevas. El starter ya incluye una CLI local para sesiones y un instalador basado en checkout; las integraciones de runtime aún requieren pruebas manuales.

El diseño debe evitar acoplar F.I.E.L.D. a un proveedor de modelos, al historial del chat o a aprobaciones humanas implícitas. También debe permitir una CLI incremental e integraciones delgadas con runtimes.

## Decisión

1. Tratar los archivos del engagement dentro de `.field/` junto con el `FIELD.md` raíz como fuente durable del proyecto. No se necesita el historial del chat para reanudar.
2. Mantener el método y los contratos F.I.E.L.D. independientes del proveedor. Una entrada de runtime solo dirige al agente seleccionado a las instrucciones canónicas y a los registros del proyecto.
3. Asignar a los scripts locales F.I.E.L.D. las operaciones del ciclo basadas en archivos. La CLI implementa init, status, doctor, resume, handoff, evaluate y validate; el instalador basado en checkout registra un enlace simbólico `field`.
4. Mantener la configuración de modelos y proveedores dentro del runtime seleccionado. F.I.E.L.D. no llama APIs de modelos por defecto ni almacena credenciales.
5. Permitir una tarea acotada activa por defecto. Los roles opcionales de planificador/evaluador requieren una justificación registrada, como riesgo, complejidad o mejora de calidad demostrada.
6. Separar el estado de máquina de sesión de los estados de revisión/aprobación de artefactos. Solo una persona responsable identificada puede confirmar una aprobación o aceptación operativa.
7. Preservar archivos del usuario: inspeccionar las rutas destino antes de escribir e informar conflictos en lugar de sobrescribir contenido silenciosamente.

## Alternativas consideradas

- **Depender del historial del chat:** descartada porque una sesión nueva debe reanudar desde el estado del proyecto.
- **Implementar un runtime de modelos propio de F.I.E.L.D.:** descartada porque la elección de runtime/proveedor pertenece al usuario y ampliaría F.I.E.L.D. más allá de su harness de workflow.
- **Hacer obligatoria la planificación/evaluación multiagente:** descartada porque agrega coordinación y costo sin necesidad demostrada para cada tarea acotada.
- **Guardar todo el ciclo solo en un archivo de handoff de sesión:** no se eligió como modelo completo porque decisiones, evidencia y metadatos del engagement necesitan ubicaciones estables; el handoff sigue siendo el resumen compacto para continuar.

## Consecuencias

- El registro de sesión usa `.field/session.json` con esquema `0.1`; está implementado, pero aún no es un contrato de compatibilidad revisado.
- El instalador del checkout crea un enlace simbólico en `~/.local/bin` por defecto y al desinstalar conserva el checkout y los workspaces generados.
- Las entradas de runtime se generan como archivos de instrucciones o reglas de proyecto, más archivos nativos de skill/agente donde el proveedor los documenta; su comportamiento debe probarse antes de afirmar compatibilidad.
- Validación y evaluación permanecen separadas: los chequeos determinísticos detectan brechas estructurales; la evaluación opcional ofrece sugerencias con evidencia; las personas deciden.
- La CLI opera con archivos locales y la biblioteca estándar de Python; no llama APIs de modelos ni almacena credenciales.

## Preguntas abiertas

- ¿Qué formatos nativos de runtime recibirán primero empaquetado de skills/agentes y cómo se probará cada uno?
- ¿Qué persona o rol del proyecto revisará y aprobará los contratos propuestos de etapas y artefactos?
- ¿Qué política de compatibilidad/versionado se adoptará después del esquema inicial de sesión `0.1`?
- ¿Quién es responsable de la reversión operativa de cada workflow y qué procedimiento de recuperación debe registrarse? La CLI local no ejecuta reversiones.

Ninguna respuesta anterior constituye aprobación ni declaración de compatibilidad. Resolver estas preguntas en los issues de implementación y actualizar este ADR cuando sea revisado.
