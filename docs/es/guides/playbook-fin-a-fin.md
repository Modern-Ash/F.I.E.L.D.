# Workflow F.I.E.L.D. — cinco etapas explícitas

<!-- language-link -->
[English](../../en/guides/end-to-end-playbook.md)

**Estado: guía operativa propuesta.** Este documento presenta el recorrido etapa por etapa de un engagement F.I.E.L.D. Los contratos de etapas y artefactos siguen siendo propuestas hasta que se revisen. Las etapas describen el trabajo; no conceden acceso, aprobación ni autoridad.

## Las cinco etapas

Usa esta secuencia como recorrido predeterminado. F.I.E.L.D. no es una cascada obligatoria: vuelve a una etapa cuando cambie la evidencia y omite una etapa solo si ya existe evidencia de salida y se registra el motivo.

| Orden | Etapa | Pregunta principal | Gate | Resultados principales |
|---|---|---|---|---|
| **1 de 5** | **F — Frame the mission / Enmarcar la misión** | ¿Qué oportunidad y resultado de negocio deberían priorizarse? | **G0 — Encaje de misión** | Misión, mapa de decisiones, portafolio de oportunidades e hipótesis de valor |
| **2 de 5** | **I — Investigate the work / Investigar el trabajo** | ¿Cómo funciona realmente el workflow y qué evidencia existe? | **G1 — Suficiencia de realidad** | Mapa del workflow, línea base, registro de evidencia y mapa de sistemas/datos |
| **3 de 5** | **E — Engineer the intervention / Diseñar la intervención** | ¿Qué debe cambiar, qué puede hacer la IA y cómo se probará con seguridad? | **G2 — Listo para construir** | Marco del problema, límite IA/persona, controles, arquitectura, evaluación y aceptación |
| **4 de 5** | **L — Launch a bounded loop / Lanzar un ciclo acotado** | ¿Qué sucede en una prueba limitada y qué decisión respalda la evidencia? | **G3 — Decisión del piloto** | Workflow acotado, resultados de prueba, señales de operadores, plan de adopción y recomendación |
| **5 de 5** | **D — Deliver, operate and learn / Entregar, operar y aprender** | ¿Quién acepta la operación, da soporte y mantiene el workflow? | **G4 — Aceptación operativa** | Preparación, plan operativo, runbook, handoff, expansión y aprendizaje reutilizable |

```mermaid
flowchart LR
    F["1/5 · F — Enmarcar"] --> G0{"G0 · Encaje de misión"}
    G0 --> I["2/5 · I — Investigar"]
    I --> G1{"G1 · Suficiencia de realidad"}
    G1 --> E["3/5 · E — Diseñar"]
    E --> G2{"G2 · Listo para construir"}
    G2 --> L["4/5 · L — Lanzar"]
    L --> G3{"G3 · Decisión del piloto"}
    G3 --> D["5/5 · D — Entregar"]
    D --> G4{"G4 · Aceptación operativa"}
    E -. "Revisar diseño" .-> I
    L -. "Revisar y volver a probar" .-> E
    D -. "Nuevo alcance o aprendizaje" .-> F
```

Un gate es un punto de revisión, no una aprobación automática. Si no se cumple su condición de salida, registra la brecha y vuelve a la etapa que pueda resolverla. La falta de responsable, permiso, aprobación, salvaguarda o evidencia esencial detiene el trabajo dependiente.

## Cómo recorrer cada etapa

Usa siempre estos seis campos:

1. **Propósito** — qué debe resolver esta etapa.
2. **Entradas** — qué información y decisiones se necesitan para empezar.
3. **Pasos de trabajo** — acciones con usuarios, responsables y especialistas.
4. **Artefactos** — registros durables que se crean o actualizan.
5. **Criterio de salida** — evidencia necesaria para avanzar.
6. **Handoff** — disparador, destinatario, entradas, próxima acción y autoridad.

No marques un artefacto Owner-validated o Approved hasta que lo confirme expresamente su responsable. Para cada artefacto conserva el ID estable y registra idioma, estado, responsable, fecha, versión, fuentes, supuestos, preguntas abiertas y autoridad. Clasifica las afirmaciones relevantes como Hecho, Inferencia, Supuesto, Propuesta o Sin resolver.

---

## Etapa 1 de 5 — F: Frame the mission / Enmarcar la misión

**Propósito:** Seleccionar una oportunidad de negocio, definir el resultado esperado, identificar a las personas y decisiones involucradas, y expresar qué evidencia podría cambiar la recomendación.

### Entradas

- Una prioridad de negocio.
- Dos o tres problemas, demoras o tareas repetitivas aportados por personas cercanas al trabajo, cuando estén disponibles.
- Contexto elegido para el engagement y sus límites de uso de datos.
- Evidencia aprobada o decisiones anteriores, si existen.

No hace falta conocer la solución en esta etapa. Empezar por el trabajo; no asumir que la respuesta es IA.

### Pasos de trabajo

1. Expresar la prioridad en lenguaje claro e identificar operadores y otras personas afectadas.
2. Describir el problema y separar hechos observados de explicaciones o hipótesis.
3. Definir el resultado observable buscado: qué debería mejorar en el trabajo y a qué resultado de negocio podría contribuir.
4. Identificar patrocinador, líder de iniciativa, líder funcional, propietario del workflow, usuarios, socios técnicos y de gobernanza, y las decisiones que podría tener cada rol. Marcar personas o autoridad desconocidas como Sin resolver.
5. Comparar candidatas:
   - **Impacto:** frecuencia, alcance y relación con la prioridad declarada.
   - **Esfuerzo:** complejidad y consistencia del workflow, gobernanza, dependencias de sistemas/datos, pruebas responsables, revisión y soporte.
   - **Confianza:** respaldo factual y supuestos materiales que podrían cambiar el impacto o esfuerzo.
6. Ordenar hasta tres candidatas como **First**, **Next** y **Later**. Dejar sin resolver lo que no tenga candidata; el roadmap se adapta y no compromete a ejecutar las tres.
7. Definir la pregunta de evidencia y una acción inmediata que pueda responderla.
8. Cuando aporte valor, registrar un compromiso de uso personal del líder: tarea de bajo riesgo, comprobación humana y aprendizaje para compartir. Registrar fallas de forma constructiva y derivar decisiones que requieran patrocinio.

### Artefactos creados o actualizados

- `mission-brief` — prioridad, problema, resultado, alcance, personas afectadas, responsable, decisión y pregunta de evidencia.
- `stakeholder-decision-map` — roles, límites de decisión, aportes/aprobaciones requeridos y brechas de escalamiento.
- `opportunity-portfolio` — candidatas, impacto/esfuerzo/confianza, evidencia, supuestos y orden First/Next/Later.
- `value-hypothesis` — cambio esperado, aporte al negocio, pregunta de línea base y señales iniciales de éxito/falla.

### Criterio de salida: G0 — Encaje de misión

Pasar a la Etapa 2 cuando una oportunidad sea específica para investigar, el resultado y el alcance se entiendan, exista un responsable del negocio o la brecha esté explícita, y haya una pregunta que pueda responder la evidencia. G0 no autoriza a experimentar.

### Handoff: F → I

- **Disparador:** La oportunidad elegida está clara para investigar el workflow real.
- **Emisor:** Líder de iniciativa con el responsable del negocio/workflow.
- **Destinatario:** Propietario del workflow y usuarios que conocen el trabajo real.
- **Entradas:** Brief de misión, oportunidad elegida, resultado buscado, roles conocidos, supuestos y preguntas abiertas.
- **Próxima acción:** Recorrer el workflow actual y establecer qué evidencia existe.
- **Autoridad:** Responsable del negocio confirma la prioridad; propietario del workflow valida hechos de proceso. La autoridad desconocida queda Sin resolver.

---

## Etapa 2 de 5 — I: Investigate the work / Investigar el trabajo

**Propósito:** Construir una visión fundada del trabajo actual, su fricción y puntos de juicio, desempeño de línea base, fuerza de evidencia y restricciones de sistemas/datos.

### Entradas

- Artefactos de la Etapa 1 y oportunidad elegida.
- Recorrido o ejemplos de usuarios y propietario del workflow.
- Registros de proceso autorizados e información de sistemas/datos.
- Una medida de línea base, o una brecha claramente etiquetada.

### Pasos de trabajo

1. Delimitar el workflow: trabajo incluido, personas afectadas, resultado, disparador/inicio, final y exclusiones.
2. Seguir un caso representativo desde el disparador hasta el cierre. Registrar entradas, sistemas, pasos, responsables, handoffs, demoras, repetición, retrabajo, excepciones y juicio.
3. Comprobar si el proceso cambia por equipo, región o tipo de caso. Separar comportamiento observado de explicación de sus causas.
4. Establecer la línea base pertinente. Registrar definición, población, método de muestreo, período, fuente, responsable de recopilar y limitaciones. Etiquetar estimaciones.
5. Crear el registro de evidencia usando el nivel más alto que tenga respaldo:
   - **First Use:** las personas probaron la tecnología.
   - **Repeat Use:** volvieron a usarla para trabajo recurrente.
   - **Work Change:** cambió el workflow o sus resultados.
   - **Business Impact:** el cambio se vincula con el resultado previsto de la organización.
6. Mapear sistemas y datos: origen/destino, información necesaria, propiedad de datos, permisos por confirmar, dependencias, restricciones y desconocidos. No inferir políticas ni derechos de acceso.
7. Validar afirmaciones importantes con quienes conocen el trabajo. Registrar descripciones contradictorias hasta que el responsable las resuelva.

### Artefactos creados o actualizados

- `operational-reality-map` — alcance, disparador, entradas, pasos reales, handoffs, fricción, excepciones, juicio, responsables y fuentes.
- `workflow-baseline` — medida, definición, población, método, período, fuente, comparación y límites.
- `evidence-ledger` — afirmación, fuente, nivel, confianza, limitación, contradicción y evidencia siguiente.
- `system-data-terrain` — sistemas, datos, preguntas de acceso/propiedad, dependencias, restricciones y aporte especializado.

### Criterio de salida: G1 — Suficiencia de realidad

Pasar a la Etapa 3 cuando el límite y los pasos importantes del workflow tengan respaldo de operadores; la línea base sea utilizable o sus brechas estén explícitas; y sean visibles excepciones, dependencias de datos/sistemas y preguntas de propiedad. Una línea base faltante puede permanecer como condición, pero nunca como supuesto tácito.

### Handoff: I → E

- **Disparador:** El workflow actual y sus brechas materiales se entienden lo suficiente para diseñar un cambio acotado.
- **Emisor:** Propietario del workflow con apoyo del líder de iniciativa.
- **Destinatario:** Propietario del workflow, socio técnico y especialistas de gobernanza pertinentes.
- **Entradas:** Mapa actual, línea base, registro de evidencia, mapa de sistemas/datos, ejemplos de usuarios y restricciones abiertas.
- **Próxima acción:** Definir mejor resultado, responsabilidades IA/personas por paso, salvaguardas y requisitos de evaluación.
- **Autoridad:** El propietario confirma estándares de proceso; responsables de datos, seguridad, privacidad y tecnología deciden en sus ámbitos.

---

## Etapa 3 de 5 — E: Engineer the intervention / Diseñar la intervención

**Propósito:** Diseñar la intervención acotada más pequeña que atienda la fricción observada, conserve responsabilidad humana y pueda evaluarse con requisitos observables.

### Entradas

- Registros de misión y valor de Etapa 1.
- Workflow, línea base, evidencia y sistemas/datos de Etapa 2.
- Estándares confirmados y aportes de especialistas.
- Permisos, aprobaciones y exclusiones explícitamente pendientes.

### Pasos de trabajo

1. Reformular el problema en términos del workflow y definir alcance, disparador, inicio/fin, personas afectadas y exclusiones.
2. Definir señales observables de éxito, falla y salvaguarda. Para cada una especificar fuente, método de captura, revisor y respuesta.
3. Asignar una responsabilidad a cada paso:
   - **La IA completa:** trabajo acotado y repetible, con entradas/salidas claras y errores observables y recuperables.
   - **La IA asiste con revisión o aprobación humana:** prepara o señala; una persona verifica y decide si continúa.
   - **La persona completa:** juicio, responsabilidad, decisiones de impacto o trabajo no autorizado para automatizar.
4. Especificar controles humanos requeridos, quién aprueba, cuándo derivar, ruta de corrección y alternativa si la IA falla o se equivoca.
5. Definir estados, acciones, permisos y evidencia: precondiciones, actores habilitados, salidas a registrar, fallas, recuperación y evidencia de auditoría.
6. Registrar riesgos y controles materiales: personas afectadas, prevención/detección, responsable, aporte especializado, aprobación, escalamiento, incertidumbre residual y condiciones de pausa/detención. No inventar políticas ni probabilidades.
7. Registrar opciones de arquitectura, restricciones, trade-offs, responsable de decisión, aprobación y condiciones para revisarla.
8. Preparar casos representativos: rutinarios, inusuales, datos ausentes/inconsistentes y fallas/excepciones cuando corresponda. Definir resultado esperado, revisor, criterios, severidad y fallas antes de probar.
9. Consolidar confirmaciones, supuestos, decisiones pendientes, aprobaciones y recomendación de readiness.

### Artefactos creados o actualizados

- `system-problem-frame` — problema acotado basado en trabajo observado.
- `ai-human-boundary` — responsabilidades y revisiones IA/personas por paso.
- `state-action-evidence-model` — estados, acciones, permisos, evidencia y recuperación.
- `governance-risk-overlay` — responsables, salvaguardas, riesgos, aprobaciones y escalamiento.
- `architecture-decision-record` — opciones, restricciones, trade-offs y decisión propuesta/aceptada.
- `eval-pack` — casos representativos y criterios observables.
- `poc-acceptance-contract` — alcance, revisores, aceptación, condiciones de detención y aprobaciones.

### Criterio de salida: G2 — Listo para construir

Pasar a la Etapa 4 solo cuando alcance, responsables, límites IA/personas, salvaguardas, requisitos, pruebas, aceptación, evidencia y decisiones abiertas estén claros para el próximo trabajo autorizado. “Listo para construir” no es permiso para usar datos, desplegar o ampliar.

### Handoff: E → L

- **Disparador:** El diseño puede probarse dentro de un alcance definido y están confirmadas las aprobaciones necesarias para esa prueba.
- **Emisor:** Propietario del workflow y socio técnico.
- **Destinatario:** Responsable de prueba/piloto, usuarios previstos y evaluadores.
- **Entradas:** Contrato de aceptación, paquete de pruebas, controles humanos, datos/alcance autorizados, línea base, soporte y condiciones de detención.
- **Próxima acción:** Configurar o construir el ciclo mínimo y ejecutar los casos acordados.
- **Autoridad:** El responsable designado autoriza la prueba. Si autoridad o permiso de datos siguen sin resolver, no iniciar la prueba dependiente.

---

## Etapa 4 de 5 — L: Launch a bounded loop / Lanzar un ciclo acotado

**Propósito:** Probar el workflow mínimo de punta a punta, apoyar a los usuarios, recoger evidencia y recomendar la decisión más pequeña que pueda defenderse.

### Entradas

- Alcance de prueba y autoridad aprobados.
- Contrato de aceptación, paquete de evaluación, límites IA/personas y salvaguardas de Etapa 3.
- Línea base, datos autorizados o sintéticos, revisores identificados y ruta de soporte/excepción.

### Pasos de trabajo

1. Configurar el ciclo mínimo: disparador, entradas, paso de IA, revisión humana, salida, excepciones, registro y recuperación/reversión.
2. Ejecutar casos representativos y comparar resultados con los criterios definidos en Etapa 3. Registrar fallas, revisiones, muestra, método y cobertura.
3. Mantener cada revisión humana requerida. Registrar si ocurrió; una buena salida no demuestra que se haya revisado.
4. Registrar señales de operadores: pasos, tiempo, revisiones, abandono, excepciones, calidad, incidentes, workarounds y demanda de soporte.
5. Diagnosticar la barrera principal de adopción con evidencia. Comprobar conocimiento y acceso; luego confianza, relevancia, ajuste al workflow, soporte y salvaguardas. Adaptar el apoyo a la barrera observada.
6. Usar ventanas 30/60/90:
   - **Primeros 30 días — Establecer:** casos adecuados, propietario de revisión, ruta de excepción, práctica con casos rutinarios e inusuales; observar pasos, tiempo, revisiones y abandono. Decidir si el proceso permite continuar en el piloto acotado.
   - **Hasta 60 días — Reforzar:** resolver fricción, actualizar guía y apoyar uso repetido dentro del alcance actual; revisar repetición, tiempo, revisiones, calidad, excepciones y soporte. Decidir Continue, Revise o Pause; este control no autoriza expansión por sí solo.
   - **Hasta 90 días — Revisar y decidir:** comparar evidencia con línea base; revisar adopción, desempeño, calidad, riesgos y contribución al resultado. Recomendar Continue, Change/Revise, Pause, Stop o Expand, sujeto a aprobaciones requeridas.
7. Adaptar el relato de valor sin cambiar los hechos: patrocinador recibe decisión/incertidumbre/pedido de aprobación; manager, conducta y monitoreo; equipo, pasos, controles humanos y ruta de feedback.
8. Registrar recomendación, condiciones, autoridad, evidencia pendiente y una siguiente acción.

### Artefactos creados o actualizados

- `minimum-viable-loop` — workflow de prueba de punta a punta y recuperación.
- `case-replay-pack` — casos rutinarios, límite y excepciones versionados.
- `evaluation-results` — resultados, fallas, método, fuerza de evidencia y límites.
- `field-signal-log` — observaciones de operadores, excepciones, fricción y seguimiento.
- `adoption-plan` — público, etapa, barrera, soporte, 30/60/90 y ritmo.
- `pilot-decision` — recomendación Revise, Pause, Stop, Continue o Expand y condiciones.

### Criterio de salida: G3 — Decisión del piloto

Revisar en conjunto evidencia, línea base, salvaguardas, responsables, capacidad y autoridad. El resultado puede ser Revise, Pause, Stop, Continue dentro del alcance autorizado o pedir aprobación separada para Expand. El piloto no autoriza expansión por sí solo.

### Handoff: L → D

- **Disparador:** La evidencia y el decisor respaldan planificar la transición, con aprobación explícita para proceder.
- **Emisor:** Propietario del workflow y líder de iniciativa.
- **Destinatario:** Responsable operativo, responsables técnicos/de soporte y aprobadores requeridos.
- **Entradas:** Decisión, pruebas/resultados, señales de adopción, riesgos, requisitos operativos y registro de aprobación.
- **Próxima acción:** Completar readiness operativa y aceptar responsabilidades de soporte/mantenimiento.
- **Autoridad:** El responsable receptor acepta operación; el uso productivo o expansión requiere decisión de la autoridad organizacional correspondiente.

---

## Etapa 5 de 5 — D: Deliver, operate and learn / Entregar, operar y aprender

**Propósito:** Transferir un workflow autorizado por separado a una operación responsable, mantenerlo y capturar aprendizajes reutilizables sin ampliar el alcance aprobado.

### Entradas

- Decisión de Etapa 4 que respalde la transición.
- Aprobaciones necesarias para operación, datos, accesos y alcance.
- Responsable receptor y contactos confirmados de tecnología, soporte, monitoreo y escalamiento.
- Límites, cobertura de pruebas, salvaguardas y recuperación conocidos.

### Pasos de trabajo

1. Revisar readiness: propietario, usuarios, controles humanos, aprobaciones de datos/acceso, confiabilidad, soporte, monitoreo, incidentes, reversión y riesgos abiertos.
2. Definir operación continua: qué se monitorea, quién revisa, cómo se controlan cambios, cómo se revisa acceso, cómo se actualiza guía y cuándo pausar o retirar. Acordar frecuencia y umbrales; no inventarlos.
3. Escribir runbook para operación normal, excepciones, corrección, escalamiento, caída, evidencia, recuperación y reversión. Enlazar procedimientos organizacionales autorizados.
4. Registrar handoff operativo: disparador, destinatario, artefactos transferidos, siguiente acción, aceptación, autoridad, limitaciones, soporte y pendientes.
5. Planificar expansión como nueva decisión acotada con su gate de evidencia, personas/trabajo afectado, dependencias, salvaguardas, aprobaciones, condiciones de detención y línea base.
6. Destilar patrones reutilizables solo si está permitido. Registrar procedencia, versión, límites y responsable de mantenimiento; excluir datos no aprobados o específicos del engagement.
7. Devolver incidentes, evidencia nueva y cambios materiales a la etapa que los decide. Cambios en workflow, datos, modelo o población pueden requerir volver a I, E o L.

### Artefactos creados o actualizados

- `production-readiness-review` — evidencia, controles, aprobaciones y brechas.
- `day-2-operations-plan` — responsable, monitoreo, soporte, cambios, mantenimiento y retiro.
- `runbook` — operación normal, excepciones, incidentes, escalamiento y recuperación.
- `handoff-record` — transferencia, aceptación, alcance, autoridad y condiciones pendientes.
- `expansion-roadmap` — nuevos alcances propuestos y sus gates de evidencia/aprobación.
- `asset-distillation-log` — patrones reutilizables permitidos y procedencia.

### Criterio de salida: G4 — Aceptación operativa

El responsable receptor acepta expresamente la responsabilidad, rutas de soporte/escalamiento, monitoreo, controles humanos, mantenimiento y condiciones restantes. Si falta responsable o aprobación requerida, no hacer la transición.

### Handoff: D → operación / F

- **Disparador:** G4 se acepta o un nuevo alcance/evidencia cambia la misión.
- **Emisor:** Equipo saliente de iniciativa/workflow.
- **Destinatario:** Responsable operativo aceptante; para una nueva oportunidad, responsables de Etapa 1.
- **Entradas:** Runbook aceptado, plan operativo, handoff, límites de evidencia y condiciones de expansión.
- **Próxima acción:** Operar dentro del alcance aprobado o iniciar un nuevo encuadre de Etapa 1.
- **Autoridad:** Aceptación operativa y expansión quedan en manos de responsables humanos identificados.

---

## Roles: entradas, resultados y límites de decisión

Los roles son funciones, no títulos obligatorios. Una persona puede cubrir varios roles; cada decisión conserva un responsable. Confirma la autoridad real con la organización.

| Rol | Entradas que recibe | Resultados/aportes | Etapas habituales |
|---|---|---|---|
| Patrocinador ejecutivo | Prioridad, relato de valor/evidencia, bloqueos y pedido de recursos/aprobación | Dirección, patrocinio, recursos/eliminación de barreras y aprobaciones de su ámbito | F, L, D |
| Líder de iniciativa de IA | Contexto, responsables, evidencia, decisiones y bloqueos | Coordina etapas, evidencia y handoffs; prepara brief al sponsor; no aprueba por otros | Todas |
| Líder funcional/departamental | Impacto en workflow, capacidad, evidencia de calidad/riesgo y alcance | Decide resultado/capacidad funcional; aprueba introducción/expansión cuando tenga autoridad confirmada | F, L, D |
| Propietario del workflow | Recorridos de operadores, línea base, excepciones, diseño y resultados | Estándares, aceptación/revisión, monitoreo y propiedad operativa | Todas |
| Administrador técnico | Solicitud autorizada de acceso/configuración, límites de sistema/datos | Ejecuta accesos/configuración dentro de autoridad delegada y registra cambios | I, E, L, D |
| Socio de adopción/enablement | Público, etapa, conducta objetivo, barrera con evidencia y controles | Práctica, orientación, coaching, feedback y soporte de adopción | F, L, D |
| Socio técnico | Mapa del workflow/datos, requisitos, restricciones, pruebas e incidentes | Aporta diseño/confiabilidad, implementación y soporte técnico | I, E, L, D |
| Socio de gobernanza | Caso de uso, datos, riesgos/controles, workflow y evidencia | Interpretación, revisión/aprobación de su ámbito y escalamiento | F, I, E, L, D |
| Usuarios previstos | Alcance, instrucciones, ejemplos, controles esperados y soporte | Evidencia de workflow, revisión propia cuando corresponda, excepciones y usabilidad | I, E, L, D |

### Campos del handoff

Cada handoff registra **disparador**, **entradas y límites de evidencia**, **emisor**, **destinatario**, **próxima acción**, **autoridad/aprobación**, **momento si está acordado** y **evidencia de cierre**. Si no se conoce responsable o autoridad, marcar Sin resolver en vez de inferirlo.

Para escalar, empezar por la guía organizacional autorizada y derivar seguridad, privacidad, acceso, interpretación de políticas, propiedad de datos, confiabilidad técnica, escalamiento del workflow o patrocinio al especialista responsable. Ver la [guía de gobernanza](gobernanza.md).

## Ceremonias: puntos de control separados de las etapas

Una ceremonia es un punto de decisión/aprendizaje, no una reunión de calendario fijo. Consulta la [guía de ceremonias](../ceremonies.md) para agendas y registros. Los puntos habituales son:

1. Enmarcar la misión (Etapa 1).
2. Capturar realidad y revisar evidencia (Etapa 2).
3. Revisar diseño y readiness (Etapa 3).
4. Revisar pruebas y adopción (Etapa 4).
5. Leer piloto y decidir transición (Etapas 4–5).
6. Preparación operativa, handoff y aprendizaje (Etapa 5).

## Caso de referencia: correspondencia rutinaria con asegurados

Este caso ficticio es ilustrativo; sus mediciones no se deben generalizar.

| Etapa | Qué registra el trabajo |
|---|---|
| **1 — F** | Priorizar correspondencia rutinaria tras una decisión de reclamo aprobada. Resultado: enviar antes las actualizaciones mientras los gestores verifican cada detalle y aprueban cada carta. |
| **2 — I** | Mapear reunir información → redactar → revisar → aprobar/derivar → enviar. Registrar mediana de línea base de 2,4 días hábiles y fricción de copiar/cambiar entre sistemas. |
| **3 — E** | La IA puede preparar un borrador desde fuentes aprobadas y señalar brechas; el gestor verifica detalles, revisa texto/tono y decide aprobar o derivar. |
| **4 — L** | Evidencia: 26/40 gestores repitieron el flujo; borradores revisados necesitaron menos cambios de redacción. La cifra de 18 a 11 minutos se describe de forma inconsistente (mediana muestreada de drafting frente a media/tiempo de selección); reconciliar definición y método. La evidencia actual respalda Work Change, no impacto demostrado en el tiempo de envío. Continue es el siguiente paso elegido solo dentro del piloto acotado; alcance y autoridad siguen sin resolver. |
| **5 — D** | No constan aprobación formal para producción/expansión, fechas, responsables nombrados ni autoridad para uso rutinario. La transición queda bloqueada hasta confirmar esas decisiones y la propiedad operativa. |

La evidencia siguiente más útil es comprobar si la correspondencia se envía antes que la línea base de 2,4 días hábiles, preservando la verificación y aprobación de los gestores.

## Guías relacionadas

- [Contrato de etapas y artefactos](../../../contracts/stages.json)
- [Catálogo de plantillas de artefactos](../../../templates/es/index.md)
- [Flujo de artefactos: entradas y salidas](../flujo-artefactos.md)
- [Responsabilidades, gobernanza y handoffs](gobernanza.md)
- [Adopción y ritmo operativo](adopcion.md)
- [Diseño, pruebas y entrega del workflow](diseno-entrega.md)
- [Ceremonias](../ceremonies.md)
- [Resumen del método F.I.E.L.D.](../method.md)

[Versión en inglés](../../en/guides/end-to-end-playbook.md)
