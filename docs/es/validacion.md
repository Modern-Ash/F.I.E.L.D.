# Validación del repositorio

<!-- language-link -->
[English](../en/validation.md)

Ejecuta localmente los mismos controles determinísticos que CI ejecuta en cada push y pull request:

```sh
python3 starter/field.py validate
```

Ejecutalo desde un checkout del código. Con la CLI instalada, indicá la ruta del checkout: `field validate RUTA`. No revisa workspaces de engagements; para eso usá `field doctor` y `field check`.

El comando usa solo la biblioteca estándar de Python. No llama a modelos ni APIs y no lee datos de clientes.

Verifica que:

- los registros de etapas y artefactos sean JSON válido, tengan IDs estables y referencias coherentes;
- cada artefacto tenga etiquetas en inglés y español y una sección correspondiente en cada catálogo localizado;
- existan los documentos humanos pareados y se enlacen entre sí;
- los enlaces Markdown locales resuelvan;
- los IDs de runtime, destinos de instrucciones y referencias oficiales sean válidos;
- las guías del starter no anuncien runtimes ausentes del registro;
- la licencia, los metadatos del paquete y la versión sean coherentes.

Los errores identifican el archivo y, cuando corresponde, el ID o idioma faltante, junto con una corrección sugerida. Hay entradas inválidas de ejemplo en [fixtures de validación](../../validation/fixtures/README.md); son muestras documentales y no se aplican a los contratos del proyecto.

CI ejecuta este comando en cada pull request y en cada push a `main`, en Ubuntu y macOS con Python 3.10 y 3.14. Ver [integración continua y releases](instalacion.md#integración-continua-y-releases).
