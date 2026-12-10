# Evaluación basada en evidencia

<!-- language-link -->
[English](../en/evaluation.md)

El evaluador verifica metadatos del contrato, registro del artefacto, idioma, alineación de etapa, IDs de evidencia y referencias a requisitos. Los hallazgos cualitativos opcionales deben provenir de un rol evaluador separado y citar evidencia.

Ejecuta:

```sh
field evaluate PAQUETE.json --workspace RUTA
```

El paquete aporta ID/ruta/versión, idioma, metadatos del evaluador, responsable de decisión, entradas de evidencia, hallazgos y ciclo de revisión. Los hallazgos ausentes o referencias sin respaldo quedan `unknown`. Un `pass` o `fail` sin un ID de evidencia válido pasa a `unknown`.

El comando guarda un registro versionado en `.field/evaluations/` y no sobrescribe uno existente. Usa `--previous RUTA` para continuar un ciclo. El máximo configurado es tres; si persisten puntos no resueltos, recomienda Pause.

Las recomendaciones pueden ser Continue, Revise, Pause o Stop. El evaluador no asigna Approved ni cambia el estado del artefacto. La autoridad permanece en la persona responsable de decisión. Los controles verifican referencias suministradas, no la verdad de fuentes ni suficiencia semántica; no se requieren llamadas a modelos/APIs ni datos de clientes.

Consulta el [ejemplo sintético](../../examples/evaluator/sample-packet.json) y las [instrucciones del evaluador](../../agent/evaluator.es.md).
