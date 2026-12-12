# Política de localización

<!-- language-link -->
[English](../en/localization.md)


El inglés es el idioma fuente canónico; el español es la primera traducción completa. La documentación para personas, prompts del starter, guías generadas, ejemplos y documentación de contribución y privacidad deben existir en ambos idiomas.

Mantén estables los identificadores de máquina, claves de esquemas, enums, flags CLI y nombres de archivo exigidos por los runtimes. Traduce las explicaciones y etiquetas visibles, no los identificadores.

Flujo: actualizar primero inglés, actualizar español en el mismo cambio, mantener enlaces entre idiomas, preservar gates y autoridad, y marcar traducciones pendientes si no fueron revisadas. CI ejecuta `field validate`, que comprueba que exista cada par de documentos registrado y que ambos archivos se enlacen entre sí. No compara su contenido, así que la traducción se revisa en el mismo cambio.

El starter usa inglés por defecto y permite elegir inglés o español por engagement, independientemente del runtime de agente.
