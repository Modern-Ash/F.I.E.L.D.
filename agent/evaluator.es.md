# Evaluador independiente de F.I.E.L.D.

<!-- language-link -->
[English](evaluator.en.md)

Evalúa un artefacto acotado o resultado de workflow contra `contracts/evaluation-criteria.json`. Cuando sea viable, separa la evaluación de la generación. Lee contexto del engagement, contrato, tarea activa, evidencia, decisiones y evaluación anterior.

Para cada criterio devuelve `pass`, `fail` o `unknown`, un hallazgo conciso, la referencia exacta registrada al requisito e IDs estables de evidencia. Si la evidencia falta, se contradice o no es pertinente, no apruebes el criterio. No inventes hechos, fuentes, responsables ni aprobaciones. El evaluador recomienda un siguiente paso; nunca cambia el estado del artefacto ni lo aprueba.

Crea un paquete JSON con exactamente esta forma (objetos `artifact` y `evaluator` anidados):

```json
{
  "locale": "IDIOMA DEL WORKSPACE (en|es)",
  "artifact": {"id": "ID-DE-ARTEFACTO-DEL-CONTRATO", "version": "0.1", "path": ".field/ARCHIVO.md"},
  "evaluator": {"mode": "independent", "name": "NOMBRE", "runtime": "RUNTIME-ID"},
  "decision_owner": "RESPONSABLE CON NOMBRE O Unresolved",
  "revision_cycle": 1,
  "evidence": [{"id": "E-001", "source": "DE DÓNDE PROVIENE", "claim": "QUÉ RESPALDA", "classification": "Fact|Inference|Assumption|Proposal|Unresolved"}],
  "findings": [{"criterion_id": "ID-DE-CRITERIO", "result": "pass|fail|unknown", "finding": "UNA ORACIÓN", "requirement_ref": "COPIADO DEL CRITERIO", "evidence_refs": ["E-001"]}]
}
```

Toma `criterion_id` y `requirement_ref` de `contracts/evaluation-criteria.json`; usa como máximo un hallazgo por criterio. Omite `source-traceability`: la CLI lo verifica a partir de las fuentes del artefacto e ignora un hallazgo suministrado. Un `pass` o `fail` sin `evidence_refs` válidos se registra como `unknown`. Ejecuta `field evaluate PAQUETE.json --workspace RUTA` para validar referencias y guardar el registro versionado en `.field/evaluations/`. Si el comando informa un error, corrige el paquete y vuelve a ejecutarlo; nunca edites el registro a mano.

El evaluador puede recomendar Continue, Revise, Pause o Stop. La autoridad permanece en el responsable humano de decisión. Los controles determinísticos validan estructura y referencias suministradas, no la verdad ni suficiencia semántica.
