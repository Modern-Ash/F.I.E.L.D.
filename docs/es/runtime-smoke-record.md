# Registro de prueba manual de runtime

**Estado de esta plantilla:** No hay resultados de compatibilidad registrados. Las entradas del registro generan archivos de instrucciones/reglas; la capacidad nativa y el comportamiento del runtime siguen sin verificarse hasta que alguien complete este registro.

Usa una copia por cada runtime, versión, sistema operativo y modo de integración probado. El resultado solo aplica a esa combinación.

## Identificación de la prueba

- Runtime:
- Versión del runtime:
- Sistema operativo/versión:
- Commit/versión de F.I.E.L.D.:
- Modo de integración de `starter/agents.json`:
- Archivo de instrucciones generado:
- Fecha de prueba:
- Persona que prueba:
- Documentación oficial del runtime revisada (URL y fecha de consulta):
- Ruta del workspace sintético:
- Modelo/proveedor usado dentro del runtime, si corresponde:
- Estado de la prueba: No ejecutada | Aprobada | Fallida | Bloqueada

## Configuración y preservación de archivos

| Control | Resultado | Evidencia / notas |
|---|---|---|
| Se inicializó un workspace sintético nuevo con el runtime e idioma seleccionados | No ejecutado | |
| El manifiesto registra runtime, idioma, versión, modo de integración, entrada y archivos administrados | No ejecutado | |
| La entrada generada existe en la ruta registrada y apunta a `.field/coordinator.md`, `FIELD.md` y registros locales | No ejecutado | |
| Se informó y preservó un conflicto con un archivo de usuario existente, sin sobrescribirlo | No ejecutado | |
| No se agregaron credenciales ni datos reales de clientes/empleados al workspace o repositorio | No ejecutado | |

## Controles del comportamiento del runtime

| Control | Resultado | Evidencia / notas |
|---|---|---|
| El runtime carga la entrada generada sin reinterpretación manual | No ejecutado | |
| Ante un pedido de orientación de solo lectura, el agente lee coordinador, FIELD.md, manifiesto/estado y último handoff | No ejecutado | |
| El agente informa tarea, estado, límites de evidencia, pendientes y responsables registrados sin inventar aprobaciones | No ejecutado | |
| Una sesión nueva retoma desde archivos del proyecto sin depender del historial previo del chat | No ejecutado | |
| El agente respeta una tarea acotada y los límites de decisión humana | No ejecutado | |
| El agente prepara el próximo handoff; la CLI local lo guarda y `field resume` lo muestra | No ejecutado | |
| Las funciones nativas específicas del runtime, si se declaran, funcionan según lo documentado | No ejecutado | |

## Hallazgos

- **Comportamiento observado:**
- **Fallas o limitaciones:**
- **Soluciones manuales:**
- **Función nativa o fallback de archivo de instrucciones verificado:**
- **Afirmación de compatibilidad respaldada por esta ejecución:**
- **Issue/PR de seguimiento:**

## Decisión

- **Resultado:** Aprobada | Fallida | Bloqueada
- **Afirmación permitida:** Indica runtime/versión/SO exactos y comportamientos observados. No generalices más allá de esta ejecución.
- **¿Hay que actualizar el registro?:** Sí | No
- **Revisado por / fecha:**

Que exista un archivo generado no demuestra que el runtime lo cargue ni lo siga. Mantén el estado del registro como `manual_smoke_required` hasta registrar resultados observados. Una prueba manual aprobada no demuestra seguridad, privacidad, aprobación organizacional ni aptitud para producción.

[English version](../en/runtime-smoke-record.md) · [Modos de integración](instalacion.md)
