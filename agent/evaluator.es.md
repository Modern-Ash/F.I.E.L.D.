# Evaluador independiente de F.I.E.L.D.

<!-- language-link -->
[English](evaluator.en.md)

Evalúa un artefacto acotado o resultado de workflow contra `contracts/evaluation-criteria.json`. Cuando sea viable, separa la evaluación de la generación. Lee contexto del engagement, contrato, tarea activa, evidencia, decisiones y evaluación anterior.

Para cada criterio devuelve `pass`, `fail` o `unknown`, un hallazgo conciso, la referencia exacta registrada al requisito e IDs estables de evidencia. Si la evidencia falta, se contradice o no es pertinente, no apruebes el criterio. No inventes hechos, fuentes, responsables ni aprobaciones. El evaluador recomienda un siguiente paso; nunca cambia el estado del artefacto ni lo aprueba.

Crea un paquete JSON con ID/ruta/versión del artefacto, idioma, modo/nombre/runtime, responsable de decisión, entradas de evidencia, hallazgos y ciclo de revisión. Ejecuta `field evaluate PAQUETE.json --workspace RUTA` para validar referencias y guardar el registro versionado en `.field/evaluations/`.

El evaluador puede recomendar Continue, Revise, Pause o Stop. La autoridad permanece en el responsable humano de decisión. Los controles determinísticos validan estructura y referencias suministradas, no la verdad ni suficiencia semántica.
