# Panel de workflows de F.I.E.L.D.

[English](README.md) · [Panel interactivo](field-board.html)

Explorá las cinco etapas, entradas y salidas, decisiones humanas, handoffs, retornos, ciclo del artefacto y ceremonias. Abrí `field-board.html` en el navegador. Funciona sin conexión e incluye inglés y español. GitHub muestra el código HTML. Descargá el archivo para abrirlo localmente.

## Importar a Miro

1. Descargá el repositorio como ZIP y extraelo.
2. Abrí un tablero de Miro. Elegí la carpeta de idioma dentro de `docs/diagrams/miro/`.
3. Arrastrá cada archivo `.mmd` al lienzo. También podés copiar el código Mermaid y usar la opción de diagramas Mermaid de Miro.
4. Ubicá primero la visión general, luego las cinco etapas, el ciclo del artefacto y las ceremonias. Agrupalos en marcos según te resulte útil.
5. Agregá responsables y enlaces a evidencia del engagement después de confirmarlos con las personas involucradas.

Miro documenta la importación Mermaid y la edición de figuras nativas en [Create Mermaid diagrams](https://help.miro.com/hc/en-us/articles/37794558249234-Create-Mermaid-diagrams). La disponibilidad puede depender del entorno de Miro. Estos archivos no se importaron a un tablero real como parte de este cambio.

## Índice de diagramas

| Archivo | Vista |
|---|---|
| [01](miro/es/01-overview.mmd) | Secuencia y decisiones |
| [02](miro/es/02-frame.mmd) | Enmarcar la misión |
| [03](miro/es/03-investigate.mmd) | Investigar el trabajo |
| [04](miro/es/04-engineer.mmd) | Diseñar la intervención |
| [05](miro/es/05-launch.mmd) | Lanzar un ciclo acotado |
| [06](miro/es/06-deliver.mmd) | Entregar, operar y aprender |
| [07](miro/es/07-artifact-lifecycle.mmd) | Crear, revisar, transferir y decidir |
| [08](miro/es/08-ceremonies.mmd) | Conversaciones de decisión y aprendizaje |

## Cómo leer el panel

Los contratos de etapa definen las salidas. Las entradas y rutas de retorno son orientación derivada de la guía y las plantillas. Cada puerta de control requiere una decisión humana. Una etapa puede omitirse con justificación registrada y evidencia de que se cumplen sus condiciones de salida. Las entradas faltantes siguen sin resolver. Las ceremonias agrupan momentos de decisión y no fijan un calendario.

El workspace inicializado contiene plantillas y registros. Los artefactos de trabajo quedan en `.field/artifacts/<artifact-id>.md`, con evidencia y decisiones en `.field/evidence.md` y `.field/decisions.md`. Consultá la [guía de artefactos](../es/flujo-artefactos.md) para los comandos y las confirmaciones.

## Fuentes y mantenimiento

Este panel es una propuesta documental basada en los [contratos de etapas](https://github.com/Modern-Ash/F.I.E.L.D./blob/fd0a87ee17408bf0b236a337b5d8e213bf4cc360/contracts/stages.json), [artefactos](https://github.com/Modern-Ash/F.I.E.L.D./blob/fd0a87ee17408bf0b236a337b5d8e213bf4cc360/contracts/artifacts.json), la [guía integral](https://github.com/Modern-Ash/F.I.E.L.D./blob/fd0a87ee17408bf0b236a337b5d8e213bf4cc360/docs/en/guides/end-to-end-playbook.md) y las [ceremonias](https://github.com/Modern-Ash/F.I.E.L.D./blob/fd0a87ee17408bf0b236a337b5d8e213bf4cc360/docs/en/ceremonies.md). No registra aprobaciones ni resultados reales. Cuando cambien los contratos o la guía, actualizá ambos idiomas, los archivos Mermaid y el HTML.
