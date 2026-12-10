# Playbook operativo de principio a fin de F.I.E.L.D.

<!-- language-link -->
[English](../../en/guides/end-to-end-playbook.md)

**Estado: guía operativa propuesta.** Este playbook explica cómo usar F.I.E.L.D. para pasar de una prioridad de negocio a una recomendación respaldada por evidencia y, cuando exista autorización separada, a un workflow operativo. Los contratos de etapas y artefactos siguen siendo propuestos hasta que se revisen. Esta guía práctica no es una aprobación, política ni reemplazo de la gobernanza local.

F.I.E.L.D. es modular. Empieza por la etapa más pequeña que permita resolver la pregunta actual del usuario. Mantén visible el ciclo completo, pero no obligues a cada engagement a recorrer todas las etapas. Una etapa solo puede omitirse si ya existe evidencia de sus condiciones de salida y se registra el motivo.

## Qué debe permitir producir el método

Al final de un engagement útil, el patrocinador y los socios transversales deberían poder ver:

- qué trabajo y resultado de negocio están dentro del alcance;
- por qué vale la pena atender esta oportunidad y qué evidencia respalda esa conclusión;
- quién es responsable de los resultados, decisiones, revisión, soporte y escalamiento;
- qué pasos puede realizar la IA, dónde solo asiste y qué queda en manos humanas;
- qué se probó, qué cambió, qué sigue incierto y qué decisión respalda la evidencia;
- qué debe ocurrir después, quién lo hará y con qué autoridad.

Un brief de estrategia o un conjunto de artefactos sirve para apoyar decisiones. No autoriza por sí mismo pruebas, uso de datos, despliegue ni ampliación.

## Ciclo de principio a fin

```mermaid
flowchart TD
    START["Solicitud, prioridad y contexto aprobado"] --> F["F · Enmarcar la misión"]
    F --> G0{"G0 · Encaje de misión"}
    G0 -->|Evidencia suficiente para investigar| I["I · Investigar el trabajo"]
    G0 -->|Aclarar prioridad, responsable o resultado| F
    I --> G1{"G1 · Suficiencia de realidad"}
    G1 -->|Workflow y brechas visibles| E["E · Diseñar la intervención"]
    G1 -->|Falta evidencia de operadores o línea base| I
    E --> G2{"G2 · Listo para construir"}
    G2 -->|Diseño y condiciones de prueba explícitos| L["L · Lanzar un ciclo acotado"]
    G2 -->|Ajustar alcance, salvaguardas o requisitos| E
    L --> G3{"G3 · Decisión del piloto"}
    G3 -->|Continuar dentro de la autoridad vigente| L
    G3 -->|Aceptación operativa autorizada por separado| D["D · Entregar, operar y aprender"]
    L -. "Revisar y volver a probar" .-> E
    D -. "Nuevo alcance o aprendizaje reutilizable" .-> F
```

Los gates son revisiones de evidencia, no aprobaciones automáticas. Si un gate no se supera, el trabajo vuelve a la etapa mínima capaz de resolver la brecha. Una aprobación, permiso, salvaguarda o responsable que falta detiene el trabajo que dependa de ello.

## Reglas aplicables en todas las etapas

1. **Empezar por el trabajo y sus resultados.** No elegir una herramienta antes de entender el workflow y a las personas que lo realizan.
2. **Usar solo contexto autorizado.** Mantener la información sensible o identificable fuera de los ejemplos, salvo que el workspace y el uso de datos estén aprobados. Usar ejemplos ficticios o generalizados cuando haga falta.
3. **Trazar las afirmaciones.** Clasificar las afirmaciones relevantes como Hecho, Inferencia, Supuesto, Propuesta o Sin resolver. Mantener la fuente junto a cada afirmación.
4. **Hacer visibles los límites de la evidencia.** Indicar población, muestra, método, período y qué no demuestra el resultado.
5. **Separar aporte, recomendación y aprobación.** Coordinar o aportar conocimiento no transfiere autoridad para decidir.
6. **Conservar la responsabilidad humana.** Una salida fluida o plausible no elimina una comprobación, juicio o aprobación humana requerida.
7. **Preguntar y esperar cuando una brecha bloquea el trabajo.** No adivinar responsables, fechas, evidencia, políticas, permisos ni aprobaciones.
8. **Cerrar cada sesión con un handoff.** Registrar disparador, entradas, destinatario, siguiente acción, autoridad, artefactos modificados y elementos sin resolver.

Cada artefacto conserva su ID estable de contrato y los metadatos comunes: idioma, estado, responsable, fecha, versión, fuentes, supuestos, preguntas abiertas y autoridad de decisión pertinente. Un artefacto no queda Owner-validated ni Approved hasta que la persona responsable lo confirme explícitamente.

## F — Frame the mission / Enmarcar la misión

**Propósito:** Elegir una oportunidad de negocio acotada, identificar a quién afecta, expresar el resultado esperado y aclarar qué decisión debe informar el trabajo.

**Entradas habituales**

- Una prioridad organizacional y dos o tres problemas, demoras o tareas repetitivas descritos por quienes hacen el trabajo.
- Estrategia, evidencia o activos de un engagement anterior aprobados para este uso.
- El contexto de trabajo elegido por el usuario y los límites de uso de información.
- Roles iniciales, necesidad de patrocinio y restricciones de decisión conocidas.

**Trabajo por realizar**

1. Escribir la prioridad de negocio en lenguaje claro. Identificar operadores y clientes u otras personas afectadas.
2. Describir el problema de trabajo antes de proponer una solución con IA. Separar observaciones de interpretaciones.
3. Formular una hipótesis de resultado observable. Describir qué debería cambiar en el trabajo y a qué resultado de negocio podría contribuir.
4. Identificar responsable de decisión, propietario del workflow, patrocinador, personas que deben aportar y autoridad que sigue sin resolver.
5. Comparar oportunidades candidatas por impacto, esfuerzo y confianza. El impacto considera frecuencia, alcance y relación con la prioridad declarada. El esfuerzo incluye complejidad del workflow, consistencia, gobernanza, dependencias, pruebas, revisión y soporte. Tratar la ubicación como hipótesis y registrar evidencia y supuestos.
6. Ordenar hasta tres candidatas como **First**, **Next** y **Later**. Dejar sin resolver las posiciones que no tengan candidata. El orden puede cambiar; no es una promesa de implementar las tres.
7. Identificar la pregunta de evidencia que podría cambiar la decisión y registrar la siguiente acción para responderla.
8. Si aporta valor, definir un compromiso creíble de uso personal: tarea de bajo riesgo, comprobación humana y aprendizaje para compartir. Registrar fallas o limitaciones de forma constructiva y elevar las decisiones que requieran patrocinio.

**Artefactos**

- `mission-brief`: prioridad, problema, resultado, alcance, personas afectadas, responsable, decisión a informar y pregunta de evidencia.
- `stakeholder-decision-map`: roles, aportes, derechos de decisión, aprobaciones y brechas de escalamiento.
- `opportunity-portfolio`: candidatas, fundamento de impacto/esfuerzo/confianza, evidencia, supuestos y secuencia First/Next/Later.
- `value-hypothesis`: cambio observable en el trabajo, aporte esperado al negocio, pregunta de línea base y señales de falla/salvaguarda.

**Gate G0 — Encaje de misión**

Avanzar cuando estén visibles una oportunidad concreta, un responsable del negocio o una brecha de propiedad explícitamente sin resolver, un alcance acotado y una pregunta que pueda responder la evidencia. Este gate no autoriza a experimentar.

**Ceremonia — Enmarcar la misión**

Convocar al líder de la iniciativa, propietario del negocio/workflow, usuarios afectados y patrocinador o responsable de decisión según haga falta. Revisar prioridad, problema, comparación de candidatas, hipótesis de resultado, derechos de decisión, preguntas abiertas y siguiente acción de evidencia. Registrar decisiones y quién tiene autoridad para tomarlas.

## I — Investigate the work / Investigar el trabajo

**Propósito:** Sustituir los supuestos sobre el workflow por una descripción respaldada por evidencia de cómo ocurre realmente el trabajo.

**Entradas habituales**

- `mission-brief`, oportunidad seleccionada, `value-hypothesis` y `stakeholder-decision-map`.
- Recorridos y ejemplos del propietario del workflow y de los usuarios previstos.
- Registros de proceso autorizados, información de sistemas y medidas de línea base.

**Trabajo por realizar**

1. Delimitar el workflow: trabajo incluido, personas afectadas, resultado, disparador/inicio, punto final y trabajo excluido.
2. Recorrer un caso representativo desde el evento inicial hasta su cierre. Capturar entradas, sistemas fuente, pasos, handoffs, demoras, retrabajo, excepciones, puntos de juicio y responsables actuales.
3. Distinguir lo observado de la explicación que una persona ofrece sobre sus causas. Registrar dónde falta evidencia o el proceso varía por equipo, región o tipo de caso.
4. Establecer la medida de línea base que corresponde al resultado. Registrar definición, población, muestreo, período, fuente, responsable y limitaciones. Si es una estimación, etiquetarla.
5. Crear un registro de evidencia. Clasificar lo demostrado como First Use, Repeat Use, Work Change o Business Impact. Usar el nivel más alto disponible y no afirmar más de lo que respalda.
6. Mapear sistemas y límites de datos: sistemas fuente/destino, información necesaria, preguntas de acceso y propiedad, dependencias, restricciones y desconocidos. No inferir políticas ni permisos.
7. Validar afirmaciones importantes con quienes conocen el trabajo. Corregir el mapa cuando su evidencia difiera y mantener visibles los conflictos hasta resolverlos.

**Artefactos**

- `operational-reality-map`: alcance, disparador, entradas, pasos, handoffs, fricción, excepciones, juicio, responsables y evidencia.
- `workflow-baseline`: medida, definición, población, método, período, fuente, comparación y límites.
- `evidence-ledger`: afirmaciones vinculadas a fuentes, nivel de evidencia, confianza, límites, contradicciones y evidencia siguiente.
- `system-data-terrain`: sistemas, datos requeridos, límites, dependencias, responsables por confirmar y restricciones.

**Gate G1 — Suficiencia de realidad**

Avanzar cuando el límite del workflow y sus pasos principales tengan respaldo de usuarios; la línea base sea utilizable o sus límites estén explícitos; y las brechas materiales de sistemas, datos, propiedad y excepciones estén visibles. Se puede seguir diseñando con una línea base débil solo si la medición faltante queda explícita como condición, no como supuesto oculto.

**Ceremonia — Captura de realidad y revisión de evidencia**

Recorrer el workflow con usuarios y propietario. Revisar un caso rutinario y, cuando exista, uno inusual o de excepción. Confirmar que el mapa separe hechos de interpretaciones y que se pueda obtener la línea base. Registrar desacuerdos abiertos y quién puede resolverlos.

## E — Engineer the intervention / Diseñar la intervención

**Propósito:** Diseñar una intervención acotada alrededor del trabajo observado, definir responsabilidades y salvaguardas, y determinar si está lista para entrar en desarrollo o pruebas.

**Entradas habituales**

- Artefactos F e I pertinentes, sobre todo mapa operativo, línea base, registro de evidencia y sistemas/datos.
- Estándares del workflow confirmados, aporte de especialistas disponible y restricciones conocidas.
- Declaración explícita de lo que no está autorizado o sigue pendiente.

**Trabajo por realizar**

1. Reformular el problema en términos del workflow. Definir casos incluidos, personas afectadas, disparador, inicio/fin, exclusiones y resultado buscado.
2. Definir señales observables de éxito, falla y salvaguarda. Asociar cada señal con fuente, método de captura, revisor y respuesta.
3. Asignar un límite a cada paso:
   - **La IA completa:** trabajo acotado y repetible, con entradas/salidas claras y errores observables y recuperables.
   - **La IA asiste con revisión o aprobación humana:** la IA prepara, resume o señala; una persona identificada verifica y decide si el trabajo continúa.
   - **La persona completa:** juicio, responsabilidad, decisiones de impacto o trabajo que no está autorizado para automatizar.
4. Hacer operativo el límite de decisión. Especificar comprobaciones, quién aprueba, cuándo derivar, cómo se corrige y qué hacer si la herramienta falla o se equivoca.
5. Modelar estados, acciones, permisos y evidencia. Identificar precondiciones, actores autorizados, salidas registradas, errores, recuperación y evidencia de auditoría. Dirigir las preguntas de acceso/permisos a sus responsables reales.
6. Crear el mapa de gobernanza y riesgos. Para cada riesgo material, registrar personas afectadas, controles preventivos/detectivos, responsable, aporte especializado, aprobación necesaria, escalamiento, incertidumbre residual y condición de pausa/detención. No inventar probabilidades ni políticas.
7. Registrar opciones, restricciones, alternativas, trade-offs y condiciones para revisar la arquitectura. Una propuesta no se vuelve decisión aceptada hasta que la confirme quien decide.
8. Preparar un paquete de evaluación y casos de prueba representativos. Incluir casos rutinarios, inusuales, con entradas ausentes/inconsistentes y de falla cuando corresponda. Definir comportamiento esperado, revisor, criterios, severidad y qué constituye una salvaguarda fallida antes de probar.
9. Consolidar el diseño en el contrato de aceptación. Identificar elementos confirmados, supuestos, decisiones abiertas, aprobaciones requeridas, evidencia faltante y recomendación: listo para definir/construir, revisar primero o todavía no está listo.

**Artefactos**

- `system-problem-frame`
- `ai-human-boundary`
- `state-action-evidence-model`
- `governance-risk-overlay`
- `architecture-decision-record`
- `eval-pack`
- `poc-acceptance-contract`

**Gate G2 — Listo para construir**

“Listo” significa que alcance, responsables, límites, salvaguardas, requisitos observables, casos representativos, criterios de aceptación, plan de evidencia y decisiones abiertas están explícitos para el próximo trabajo autorizado. No aprueba acceso a datos, salida a producción ni uso más amplio.

**Ceremonia — Revisión del diseño de intervención**

Revisar el proceso de principio a fin, no solo la salida del modelo. Incluir usuarios y propietario del workflow, socio técnico, administrador y especialistas de gobernanza cuando haya decisiones de su competencia. Recorrer un caso normal y una ruta de falla/excepción. Registrar aportes versus aprobaciones, cambios solicitados, riesgos pendientes y responsable de decisión.

## L — Launch a bounded loop / Lanzar un ciclo acotado

**Propósito:** Probar el workflow mínimo de punta a punta con seguridad, apoyar a sus usuarios, reunir evidencia y producir una recomendación acotada.

**Entradas habituales**

- Alcance y condiciones aprobados, `poc-acceptance-contract`, `eval-pack`, línea base y `ai-human-boundary`.
- Entorno de prueba acotado y solo datos autorizados o sintéticos.
- Revisores identificados y ruta de soporte/escalamiento, o bloqueos pendientes explícitos.

**Trabajo por realizar**

1. Construir o configurar el ciclo viable mínimo: disparador, entradas, paso de IA, revisión humana, salida, excepción, registro y recuperación/reversión.
2. Reproducir casos representativos y registrar resultados frente a criterios acordados previamente. Incluir fallas y revisiones, no solo casos exitosos.
3. Mantener la revisión humana definida. Registrar si ocurrió cada control requerido; no inferir cumplimiento porque la salida parezca buena.
4. Mantener un registro de señales de operadores: fricción, revisiones, abandono, excepciones, pedidos de soporte, calidad y workarounds. Separar observación de interpretación.
5. Diagnosticar la adopción antes de elegir soporte. Comprobar conocimiento y acceso; luego evaluar confianza, relevancia, ajuste al workflow, soporte, confianza en el sistema y salvaguardas. Responder a la barrera principal respaldada por evidencia.
6. Preparar un plan 30/60/90 como ventanas de planificación, no como fechas inventadas:
   - **Primeros 30 días — Establecer:** casos apropiados, propiedad de revisión y ruta de excepción; practicar con casos rutinarios e inusuales; observar pasos, tiempo, revisiones y abandono. Preguntar si el proceso revisado permite continuar dentro del piloto acotado.
   - **Hasta 60 días — Reforzar:** responder a fricciones, actualizar orientación y sostener el uso repetido dentro del piloto vigente; revisar repetición, tiempo de tarea, revisiones, calidad, excepciones y demanda de soporte. Decidir Continue, Revise o Pause. Este control por sí solo no autoriza ampliar.
   - **Hasta 90 días — Revisar y decidir:** comparar evidencia del piloto con la línea base; revisar adopción, desempeño, calidad, riesgo y contribución al resultado esperado. Recomendar Continue, Change/Revise, Pause, Stop o Expand, sujeto a aprobaciones y revisión humana requeridas.
7. Clasificar correctamente los niveles:
   - **First Use:** las personas lo probaron.
   - **Repeat Use:** volvieron a usarlo para trabajo recurrente.
   - **Work Change:** cambió el workflow o sus resultados.
   - **Business Impact:** el cambio se conecta con el resultado previsto de la organización.
8. Adaptar el relato de valor sin alterar hechos ni límites. Patrocinador: decisión, afirmación más sólida, incertidumbre y pedido de aprobación/recursos. Manager: conducta a reforzar, monitorear y apoyar. Equipo: modo de uso, controles humanos y dónde reportar problemas.
9. Recomendar el siguiente paso más pequeño que respalden evidencia y autoridad: Revise, Pause, Stop, Continue o Expand. Indicar condición y evidencia siguiente. Una recomendación no equivale a aprobación.

**Artefactos**

- `minimum-viable-loop`
- `case-replay-pack`
- `evaluation-results`
- `field-signal-log`
- `adoption-plan`
- `pilot-decision`

**Gate G3 — Decisión del piloto**

La evidencia, línea base, señales de salvaguarda, responsables, capacidad y autoridad se revisan en conjunto. Continue significa dentro del alcance ya autorizado. Expand requiere una aprobación separada de la persona autorizada; la evidencia del piloto no la concede.

**Ceremonias — Revisión de build/evaluación, lectura del piloto y seguimiento de adopción**

Usar el foro de revisión existente cuando sea adecuado. El líder de iniciativa puede coordinar; el propietario del workflow conserva la responsabilidad por estándares y resultados; el patrocinador participa cuando hacen falta respaldo, recursos, eliminación de barreras o aprobación transversal. Registrar evidencia, decisión, responsable, condiciones y siguiente revisión.

## D — Deliver, operate and learn / Entregar, operar y aprender

**Propósito:** Transferir un workflow autorizado por separado a una operación responsable, sostenerlo y convertir aprendizajes seguros en activos reutilizables.

**Entradas habituales**

- Decisión del piloto que respalde la transición y las aprobaciones formales que correspondan.
- Responsabilidades operativas validadas, soporte técnico, escalamiento, monitoreo y mantenimiento.
- Límites conocidos, evidencia de pruebas, riesgos abiertos y necesidades de recuperación/reversión.

**Trabajo por realizar**

1. Confirmar aceptación operativa: propietario receptor, alcance, usuarios, controles humanos, datos/accesos aprobados, confiabilidad técnica, cobertura de soporte, monitoreo, respuesta a incidentes, reversión y aprobaciones especializadas.
2. Preparar el plan de operación continua: qué se monitorea, quién revisa señales, cómo se controlan cambios, cómo se revisan accesos, cómo se mantiene vigente la guía y cuándo se pausa o retira el uso. Umbrales y frecuencia deben acordarse, no inventarse.
3. Escribir un runbook para operación normal, excepciones, correcciones, escalamiento, caídas/fallas, captura de evidencia, recuperación y reversión. Enlazar procedimientos organizacionales autorizados, no recrear políticas.
4. Completar el registro de handoff: disparador, artefactos transferidos, destinatario, siguiente acción, aceptación del propietario, límites conocidos, autoridad, pendientes y soporte.
5. Planificar cualquier expansión como una nueva decisión acotada: gate de evidencia, nuevo workflow/usuarios, dependencias, capacidad, salvaguardas, aprobaciones, condiciones de detención y línea base del nuevo alcance.
6. Extraer patrones reutilizables solo si está permitido: casos de evaluación genéricos, instrucciones, salvaguardas, patrones operativos y aprendizajes con procedencia, versión, límites de reutilización y responsable de mantenimiento. Excluir datos específicos del cliente o no aprobados.
7. Devolver incidentes, nueva evidencia y cambios a la etapa responsable. Un cambio material en workflow, datos, modelo o población puede requerir volver a I, E o L.

**Artefactos**

- `production-readiness-review`
- `day-2-operations-plan`
- `runbook`
- `handoff-record`
- `expansion-roadmap`
- `asset-distillation-log`

**Gate G4 — Aceptación operativa**

El propietario receptor acepta explícitamente responsabilidades, rutas de soporte/escalamiento, monitoreo, controles humanos, mantenimiento y condiciones pendientes. Si no se confirma propietario operativo o aprobación requerida, registrar la brecha y detener la transición.

**Ceremonias — Preparación operativa y handoff; retrospectiva de aprendizaje**

La revisión de preparación verifica evidencia y autoridad. El handoff se completa únicamente con aceptación del responsable receptor. La retrospectiva captura aprendizaje reutilizable y comentarios de producto sin transferir datos no autorizados ni implicar una aprobación más amplia.

## Mapa operativo de roles

Los roles son funciones, no títulos obligatorios. Una persona puede cubrir más de un rol, pero cada decisión conserva un responsable único. La tabla describe contribuciones típicas; no asigna autoridad a una organización concreta.

| Rol | Entradas que necesita | Resultados o decisiones que aporta | Etapas principales |
|---|---|---|---|
| Patrocinador ejecutivo | Prioridad, resumen de valor/evidencia, bloqueos transversales, pedidos de recursos y aprobación | Dirección, patrocinio, recursos/eliminación de barreras y aprobaciones que le correspondan | F, L, D |
| Líder de iniciativa de IA | Contexto estratégico, mapa de interesados, evidencia, estado, decisiones y handoffs abiertos | Coordina, prepara briefs de decisión, sigue evidencia y escaladas; no reemplaza responsables | Todas |
| Líder funcional/departamental | Impacto en workflow, capacidad, evidencia de calidad/riesgo, alcance y carga operativa | Decisiones sobre resultados y capacidad funcional; aprueba introducir o ampliar workflow cuando tenga autoridad confirmada | F, L, D |
| Propietario del workflow | Recorridos con usuarios, evidencia de workflow/línea base, diseño, excepciones y cambios propuestos | Estándares de proceso, recomendación de aceptación/revisión, responsabilidad operativa y monitoreo | Todas |
| Administrador técnico | Pedido de acceso/configuración, mapa de datos/sistemas y requisitos aprobados | Cambios de acceso/configuración dentro de su autoridad delegada; registros de permisos y cambios | I, E, L, D |
| Socio de enablement/adopción | Público/etapa, conducta prevista, barrera observada, guía y controles humanos | Prácticas, materiales, coaching, retroalimentación y soporte de adopción | F, L, D |
| Socio técnico | Mapa del workflow y datos, requisitos, restricciones, casos de evaluación y señales de incidentes | Aporte de diseño/confiabilidad, soporte de implementación, diagnóstico y plan de mantenimiento | I, E, L, D |
| Socio de gobernanza | Caso de uso, datos, mapa de riesgos/controles, workflow, evidencia y cambio previsto | Interpretación especializada y revisiones/aprobaciones de su ámbito; orientación de escalamiento | F, I, E, L, D |
| Usuarios previstos | Ejemplos reales, alcance, instrucciones, soporte, salidas y expectativas de revisión | Evidencia del workflow, retroalimentación, revisión/aprobación de su trabajo cuando corresponda, excepciones y señales de usabilidad | I, E, L, D |

### Contrato de decisión y handoff

Para cada decisión recurrente, registrar **responsable**, **roles consultados**, **autoridad de aprobación**, **alcance de su autoridad**, **ruta de escalamiento** y **evidencia necesaria**. Si la autoridad se desconoce, marcarla Sin resolver.

Cada handoff debe incluir:

| Campo | Detalle requerido |
|---|---|
| Disparador | Evento o condición que inicia la transferencia |
| Entradas | Evidencia, solicitud, contexto, decisión previa y límites |
| Emisor | Rol que prepara el handoff |
| Destinatario | Rol/persona responsable de continuar |
| Siguiente acción | Acción o decisión específica esperada |
| Autoridad | Quién decide, quién asesora y quién debe aprobar |
| Momento | Fecha/evento solo si se acordó; si no, Sin resolver |
| Cierre | Qué confirma recepción, decisión o finalización |

Patrón genérico de handoff entre etapas:

```mermaid
sequenceDiagram
    participant U as Usuarios previstos
    participant W as Propietario del workflow
    participant L as Líder de iniciativa
    participant S as Patrocinador o decisor
    U->>W: Ejemplos, excepciones y señales de revisión
    W->>L: Evidencia de workflow validada y recomendación
    L->>S: Brief de decisión, incertidumbre y pedido de apoyo
    S-->>L: Decisión o solicitud de más evidencia
    L-->>W: Decisión, condiciones y siguiente acción
```

Este patrón es genérico. Sustituir roles por personas confirmadas y conservar los límites reales de autoridad.

## Ceremonias y registros

Las ceremonias son momentos de decisión/aprendizaje, no reuniones obligatorias con calendario fijo. Se pueden combinar en engagements pequeños. En cada una registrar roles asistentes, entradas revisadas, evidencia y límites, decisiones, elementos abiertos, responsable y siguiente acción.

| Ceremonia | Preparación | Preguntas a resolver | Registro y handoff |
|---|---|---|---|
| Enmarcar la misión | Prioridad, oportunidades, roles iniciales | ¿Qué trabajo y resultado importan? ¿Quién decide? ¿Qué evidencia cambiaría la prioridad? | Brief de misión, oportunidad elegida, mapa de decisiones, pregunta de evidencia |
| Capturar la realidad | Alcance, casos, disponibilidad de operadores | ¿Qué ocurre realmente, incluidas excepciones y juicio? ¿Qué es hecho y qué explicación? | Mapa operativo, brechas de evidencia, trabajo de línea base |
| Revisar alcance/evidencia | Mapa actual, línea base, sistemas/datos | ¿Se entiende el trabajo lo suficiente para diseñar? ¿Qué supuestos cambiarían la decisión? | Resultado G1, validaciones necesarias y evidencia siguiente |
| Revisar diseño de intervención | Señales, límites IA-persona, riesgos, ADR, casos | ¿Qué hace la IA, qué hace la persona, quién aprueba y cómo se detecta/revierte una falla? | Decisión de diseño, salvaguardas, brechas/condiciones G2 |
| Revisar build/evaluación | Ciclo versionado y resultados | ¿Qué pasó/falló? ¿Se respetó revisión humana? ¿Qué afirmaciones admite esta evidencia? | Resultados, revisiones y condiciones de detención/reprueba |
| Leer resultados del piloto | Línea base, uso/cambios, señales de operadores | ¿Revise, Pause, Stop, Continue o pedir aprobación para Expand? ¿Qué falta saber? | Decisión del piloto, aprobación necesaria, próxima medida |
| Revisar adopción | Etapa, evidencia de barrera, plan 30/60/90 | ¿El soporte corresponde a barrera y etapa observadas? | Acción de soporte actualizada, evidencia, responsable y punto de revisión |
| Preparar operación/handoff | Revisión de preparación, plan y runbook | ¿Está listo y autorizado el responsable receptor? ¿Existen rutas reales de soporte/reversión? | Aceptación o bloqueos; no se transfiere sin aprobación |
| Retrospectiva de aprendizaje | Lecciones y procedencia | ¿Qué puede reutilizarse con seguridad? ¿Qué queda limitado al engagement? | Registro de activos, responsable de mantenimiento y límites de reutilización |

## Ejemplo trabajado: correspondencia rutinaria con asegurados

Este ejemplo ficticio muestra cómo separar evidencia, autoridad y brechas.

- **Resultado buscado:** enviar antes la correspondencia rutinaria después de aprobar una decisión de reclamo, manteniendo la verificación de cada detalle y la aprobación de cada carta por los gestores.
- **Línea base:** la mediana desde la aprobación de la decisión hasta el envío figura como 2,4 días hábiles.
- **Señales del piloto:** 26 de 40 gestores usaron el flujo de redacción más de una vez; los borradores revisados requirieron menos cambios de redacción.
- **Medida de tiempo por reconciliar:** el material suministrado describe el resultado de redacción de 18 a 11 minutos con términos diferentes (mediana muestreada de drafting frente a media/tiempo de selección). Conservar la observación numérica, pero reconciliar métrica, estadístico y método antes de formular una afirmación más fuerte.
- **Nivel de evidencia:** Work Change es el nivel más alto respaldado por el resumen disponible. No demuestra un envío más rápido frente a la línea base de 2,4 días ni que cada carta haya conservado verificación y aprobación humana.
- **Siguiente paso elegido en este ejemplo:** Continue dentro del piloto acotado actual. Siguen sin resolver los límites formales del piloto, la aprobación organizacional para continuar, responsables identificados, fechas y autoridad para uso rutinario o expansión.
- **Adopción:** 26 gestores repitieron el uso, pero no está demostrada la integración al trabajo normal. La barrera principal no está determinada. Se propone recoger comentarios tanto de quienes repitieron como de quienes no aparecen con uso repetido, sin presuponer las causas.
- **Disciplina de decisión:** la señal del piloto no autoriza ampliación. Medir tiempo de envío y conservar revisión humana; luego decidir por separado con el responsable autorizado.

## Índice de artefactos por etapa

| Etapa | Registros de trabajo |
|---|---|
| F | Brief de misión; Mapa de interesados y decisiones; Portafolio de oportunidades; Hipótesis de valor |
| I | Mapa de realidad operativa; Línea base del workflow; Registro de evidencia; Mapa de sistemas y datos |
| E | Marco del problema del sistema; Límite IA-personas; Modelo de estados, acciones y evidencia; Mapa de gobernanza y riesgos; Registro de decisión arquitectónica; Eval Pack; Contrato de aceptación del POC |
| L | Ciclo viable mínimo; Paquete de reproducción de casos; Resultados de evaluación; Registro de señales de operadores; Plan de adopción; Decisión del piloto |
| D | Revisión de preparación productiva; Plan de operación continua; Runbook; Registro de handoff operativo; Roadmap de expansión; Registro de destilación de activos |

Usa el [catálogo de plantillas](../../../templates/es/index.md) para crear registros. Consulta el [flujo de artefactos](../flujo-artefactos.md) para un mapa breve de entradas y salidas, la [guía de gobernanza](gobernanza.md) para escalamiento, la [guía de adopción](adopcion.md) para el plan de soporte y la [guía de diseño y entrega](diseno-entrega.md) para diseño y evaluación.

[Playbook en inglés](../../en/guides/end-to-end-playbook.md) · [Método F.I.E.L.D.](../method.md)
