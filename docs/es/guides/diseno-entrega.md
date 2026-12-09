# Diseño, pruebas y entrega del workflow — F.I.E.L.D.

[English version](../../en/guides/workflow-delivery.md) · [Plantillas de artefactos](../../../templates/es/index.md)

Empieza por el trabajo y el resultado esperado, no por una herramienta elegida. Mantén el alcance acotado y haz visibles la evidencia, la responsabilidad humana y la propiedad operativa antes de construir o ampliar el uso.

## 1. Delimitar el workflow

Nombra el trabajo incluido, las personas afectadas, el resultado esperado, el disparador/inicio, el punto final y lo que queda fuera de alcance. Cuando sea posible, confirma el alcance con el responsable del workflow y los operadores.

## 2. Mapear el workflow actual

Sigue el trabajo desde su evento inicial. Registra:

- entradas y sistemas de origen;
- pasos reales y handoffs;
- demoras, repeticiones, retrabajo y otras fricciones;
- excepciones y puntos que requieren juicio humano;
- responsable actual y evidencia de las afirmaciones relevantes.

La fricción señala una pregunta para investigar; no demuestra que la IA sea la respuesta correcta. Puede indicar un problema de proceso o sistema que convenga resolver directamente.

Plantilla: [Mapa de realidad operativa](../../../templates/es/I-investigate.md#operational-reality-map).

## 3. Definir un mejor resultado y salvaguardas

Describe la mejora observable del trabajo antes de decidir qué aporta la IA. Define señales de éxito, falla y salvaguardas. Conecta el resultado con la línea base e indica cómo se observará. Identifica estimaciones y brechas de medición abiertas.

## 4. Explicitar los límites entre IA y personas

Para cada paso, elige un patrón de responsabilidad:

- **La IA completa:** trabajo acotado y repetible, con entradas/salidas claras y errores observables y recuperables.
- **La IA apoya con revisión o aprobación humana:** la IA prepara o marca trabajo; una persona identificada lo verifica y decide si puede avanzar.
- **La persona completa:** trabajo que requiere juicio, responsabilidad o una decisión que sigue siendo humana.

Especifica quién verifica los detalles, quién aprueba la salida, qué casos deben derivarse y cómo se escalan las excepciones. Que una salida de IA parezca correcta no elimina la revisión humana requerida. Las personas siguen siendo responsables del resultado del trabajo.

Plantilla: [Límite IA-personas](../../../templates/es/E-engineer.md#ai-human-boundary).

## 5. Definir requisitos y evaluación representativa

Convierte el diseño en requisitos observables. Prepara casos rutinarios, de borde y de excepción con entradas sintéticas o autorizadas. Define comportamiento esperado, criterios de evaluación, severidad, revisor humano y condiciones de detención antes de interpretar resultados.

Registra resultados, fallas, límites y nivel de evidencia. La falta de evidencia o una contradicción es una brecha, no un aprobado.

Plantillas: [Paquete de evaluación](../../../templates/es/E-engineer.md#eval-pack), [Paquete de reproducción de casos](../../../templates/es/L-launch.md#case-replay-pack) y [Resultados de evaluación](../../../templates/es/L-launch.md#evaluation-results).

## 6. Decidir si el diseño está listo para construir

Reúne en un registro alcance, responsables, mapa del workflow, mejor resultado, límites IA-personas, salvaguardas, requisitos, casos de prueba, necesidades de evidencia, supuestos y decisiones pendientes. Recomienda **listo para definir/construir**, **revisar primero** o **aún no listo**, e indica qué evidencia o decisión cambiaría la recomendación. Estar listo no significa tener aprobación para desplegar.

Plantilla: [Contrato de aceptación del POC](../../../templates/es/E-engineer.md#poc-acceptance-contract).

## 7. Ejecutar un piloto acotado y decidir

Mantén explícitos el alcance y la autoridad del piloto. Compara resultados con la línea base, recopila señales de operadores y conserva controles humanos. El responsable a cargo recomienda Revise, Pause, Stop, Continue o Expand; ampliar requiere las aprobaciones correspondientes.

## 8. Preparar operación y handoff

Antes del uso rutinario, registra aceptación del responsable operativo, ruta de soporte, monitoreo, mantenimiento, respuesta a incidentes, escalamiento, reversión, revisión de accesos y condiciones de retiro. El handoff identifica disparador, entradas, destinatario, próxima acción y autoridad de decisión. Conserva solo activos reutilizables cuya procedencia y permisos permitan reutilizarlos.

Plantillas: [Revisión de preparación productiva](../../../templates/es/D-deliver.md#production-readiness-review), [Plan de operación continua](../../../templates/es/D-deliver.md#day-2-operations-plan), [Runbook](../../../templates/es/D-deliver.md#runbook) y [Registro de handoff operativo](../../../templates/es/D-deliver.md#handoff-record).
