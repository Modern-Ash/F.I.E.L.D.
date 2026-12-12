# Contribuir a F.I.E.L.D.

[English](CONTRIBUTING.md)

Este repositorio es el engine de F.I.E.L.D.: la CLI, los procedimientos del agente, las plantillas y los contratos. Para usar F.I.E.L.D. en un proyecto, empezá por [tu primer engagement](docs/es/guides/primer-engagement.md).

## Preparar el entorno

Necesitás Git, Python 3.10 o superior y acceso al repositorio. La CLI usa solo la biblioteca estándar de Python, así que no hay que instalar nada más.

```sh
git clone https://github.com/Modern-Ash/F.I.E.L.D..git field
cd field
python3 starter/field.py --version
```

Ejecutá la CLI desde el checkout con `python3 starter/field.py COMANDO`. Para tenerla como `field`, usá `./scripts/install.sh`, que crea un enlace a tu checkout. Se detiene si ya existe otro comando `field` en `~/.local/bin`, por ejemplo uno instalado con uv.

Probá tus cambios en un workspace temporal, no en este repositorio:

```sh
python3 starter/field.py init /tmp/field-try --runtime claude-code --lang es --name "Prueba"
```

## Dónde está cada cosa

| Ruta | Contenido |
|---|---|
| `starter/` | La CLI, sus pruebas, el registro de runtimes (`agents.json`) y la versión |
| `agent/` | Coordinador, evaluador y procedimientos guiados que se copian a cada workspace |
| `templates/`, `contracts/` | Plantillas de artefactos y contratos de etapas, artefactos y evaluación |
| `docs/`, `examples/` | Documentación y ejemplos sintéticos |
| `scripts/`, `.github/workflows/` | Scripts para colaboradores, CI y el workflow de release |

Las skills nativas solo apuntan al procedimiento en `agent/commands/`. Cambiá el procedimiento, no cada skill.

## Reglas

- **Dos idiomas.** Actualizá las versiones en inglés y español en el mismo cambio, o marcá la traducción como pendiente. El inglés es canónico. Agregá cada par nuevo de documentos a `PAIRED_DOCS` en `starter/field_validate.py`.
- **Identificadores estables.** No cambies IDs de artefactos, gates, opciones de la CLI ni archivos que exige un runtime.
- **Sin dependencias nuevas** cuando alcanza la biblioteca estándar.
- **Nada inventado.** No agregues evidencia, aprobaciones, responsables ni resultados de pruebas que no existan.
- **Solo datos sintéticos.** No incluyas datos de clientes o empleados, ni credenciales, en código, ejemplos, pruebas o issues.
- **Deciden las personas.** Ningún cambio puede hacer que la CLI o un agente apruebe trabajo o decida un gate por su cuenta.
- **Los archivos del usuario se respetan.** La CLI no debe sobrescribir ni borrar registros del engagement ni archivos que no creó.
- **Runtimes.** Antes de agregar o cambiar uno, revisá la documentación oficial vigente del proveedor. No lo marques `smoke_reviewed` hasta que una persona revise una [prueba registrada](docs/es/runtime-smoke-record.md).

Los contratos de etapas y artefactos son propuestas hasta que se revisen explícitamente.

## Verificar tu cambio

```sh
python3 starter/field.py validate
python3 -m unittest discover -s starter -p 'test_*.py'
```

Agregá una prueba cuando cambies el comportamiento de la CLI. Si cambiás el empaquetado, construí y probá también el paquete; este paso descarga herramientas de build:

```sh
python3 -m venv /tmp/field-build
/tmp/field-build/bin/pip install build
/tmp/field-build/bin/python -m build --outdir /tmp/field-dist
scripts/package-smoke.sh /tmp/field-dist
```

## Abrir un pull request

1. Creá una rama desde `main` y abrí el pull request **contra `main`**. Si depende de otro pull request abierto, aclaralo y cambiá su base a `main` antes de mergearlo.
2. Explicá el problema, el cambio y qué probaste y qué no.
3. Si los usuarios van a notar el cambio, agregá una línea en "Sin publicar" en los dos [changelogs](CHANGELOG.es.md).
4. Esperá a que CI pase en Ubuntu y macOS.

Un mantenedor decide qué se mergea. Informá errores y proponé cambios en [issues](https://github.com/Modern-Ash/F.I.E.L.D./issues). Para una vulnerabilidad, seguí la [política de seguridad](SECURITY.es.md).

## Publicar una release

Para mantenedores:

1. En un mismo pull request, fijá la versión en `starter/version.json`, actualizá la versión en los comandos de instalación y reemplazá "Sin publicar" en los dos changelogs por la versión y la fecha.
2. Cuando esté mergeado y CI pase en `main`, empujá el tag correspondiente. Ver [integración continua y releases](docs/es/instalacion.md#integración-continua-y-releases).
3. Verificá que la release publicada se instale y que sus checksums coincidan.

F.I.E.L.D. se publica bajo la [licencia MIT](LICENSE).
