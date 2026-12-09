# ADR 0001: Límites del harness F.I.E.L.D. y estado durable

<!-- language-link -->
[English](../../en/decisions/0001-harness-boundaries.md)


- **Estado:** Propuesta
- **Fecha:** 2026-12-09
- **Responsables de decisión:** Sin resolver
- **Relacionado:** [Arquitectura del harness](../harness.md), issues [#9](https://github.com/Modern-Ash/field/issues/9), [#10](https://github.com/Modern-Ash/field/issues/10), [#11](https://github.com/Modern-Ash/field/issues/11)

## Contexto

F.I.E.L.D. debe funcionar mediante el runtime de agente que elija el usuario y continuar entre sesiones nuevas. El starter actual crea algunos registros Markdown y un archivo de instrucciones para el runtime, pero el repositorio aún no define un esquema común de sesión ni el ciclo completo de instalación.

El diseño debe evitar acoplar F.I.E.L.D. a un proveedor de modelos, al historial del chat o a aprobaciones humanas implícitas. También debe permitir una CLI incremental e integraciones nativas delgadas.

## Decisión

1. Tratar los archivos del engagement dentro de `.field/` junto con el `FIELD.md` raíz como fuente durable del proyecto. No se necesita el historial del chat para reanudar.
2. Mantener el método y los contratos F.I.E.L.D. independientes del proveedor. El adaptador de runtime solo dirige al agente seleccionado a las instrucciones canónicas y a los registros del proyecto.
3. Asignar a los scripts locales F.I.E.L.D. las operaciones del ciclo basadas en archivos. El starter ya implementa init, status, resume y handoff en starter/field.py; el empaquetado y la validación siguen planificados.
4. Mantener la configuración de modelos y proveedores dentro del runtime seleccionado. F.I.E.L.D. no llama APIs de modelos por defecto ni almacena credenciales.
5. Permitir una tarea acotada activa por defecto. Los roles opcionales de planificador/evaluador requieren una justificación registrada, como riesgo, complejidad o mejora de calidad demostrada.
6. Separar el estado de máquina de sesión de los estados de revisión/aprobación de artefactos. Solo una persona responsable identificada puede confirmar una aprobación o aceptación operativa.
7. Preservar archivos del usuario: inspeccionar todas las rutas destino antes de escribir e informar conflictos sin escrituras parciales ni silenciosas.

## Alternativas consideradas

- **Depender del historial del chat:** descartada porque una sesión nueva debe reanudar desde el estado del proyecto.
- **Implementar un runtime de modelos propio de F.I.E.L.D.:** descartada porque la elección de runtime/proveedor pertenece al usuario y ampliaría F.I.E.L.D. más allá de su harness de workflow.
- **Hacer obligatoria la planificación/evaluación multiagente:** descartada porque agrega coordinación y costo sin necesidad demostrada para cada tarea acotada.
- **Guardar todo el ciclo solo en un archivo de handoff de sesión:** no se eligió como modelo completo porque decisiones, evidencia y metadatos del engagement necesitan ubicaciones estables; el handoff sigue siendo el resumen compacto para continuar.

## Consecuencias

- El formato y esquema del registro de sesión deben especificarse antes de implementar el issue #9.
- El instalador debe mantener un manifiesto de archivos y distinguir los archivos creados por F.I.E.L.D. de los archivos preexistentes antes de ofrecer actualización o eliminación.
- Se pueden agregar adaptadores nativos por separado, siempre que apunten al mismo método y estado F.I.E.L.D.
- Validación y evaluación permanecen separadas: los chequeos determinísticos detectan brechas estructurales; la evaluación opcional ofrece sugerencias con evidencia; las personas deciden.
- La CLI debería comenzar con operaciones locales y mantener pocas dependencias cuando sea posible.

## Preguntas abiertas

- ¿Qué formato y política de versionado debe usar el registro de sesión del issue #9?
- ¿Se distribuirá `field init` como comando Python instalable, script independiente o ambos?
- ¿Qué integraciones nativas de runtime tendrán smoke test para el primer release?
- ¿Qué persona o rol del proyecto revisará y aprobará los contratos propuestos?
- ¿Qué comportamiento de actualización/desinstalación es seguro cuando los usuarios editan archivos generados?

Ninguna respuesta anterior constituye aprobación ni declaración de compatibilidad. Resolver estas preguntas en los issues de implementación y actualizar este ADR cuando sea revisado.
