# Política de seguridad

[English](SECURITY.md)

## Informar una vulnerabilidad

**Contacto para reportes: Unresolved (sin definir).** El proyecto todavía no designó un contacto privado de seguridad. Hasta que lo haga, avisá por mensaje privado al mantenedor que te dio acceso al repositorio.

No pongas los detalles en un issue ni en un pull request: los puede leer cualquiera con acceso al repositorio. No envíes credenciales ni datos reales de clientes.

Incluí la versión (`field --version`), el sistema operativo, los pasos para reproducir el problema con datos sintéticos y su impacto.

No hay un tiempo de respuesta comprometido. Las correcciones se publican en una release nueva; no hay compromiso de corregir versiones anteriores.

## Qué protege F.I.E.L.D. y qué no

- **Solo local.** La CLI lee y escribe archivos locales. No llama APIs de modelos, no usa la red ni pide credenciales. Instalarla sí usa la red.
- **Tu agente es independiente.** El agente que elijas lee el workspace y puede enviar su contenido al proveedor del modelo. Sus permisos y su manejo de datos dependen de ese producto y de tu configuración.
- **El workspace no está cifrado.** Todo lo que hay en `.field/` es texto plano, incluidos los archivos reemplazados en `.field/backups/`. No guardes credenciales ahí y revisá quién puede leer el repositorio donde lo commiteás.
- **Los archivos del workspace son instrucciones.** El agente sigue `.field/` y el archivo de instrucciones del runtime. Revisá los cambios en esos archivos, y revisá un workspace que te pase otra persona antes de abrirlo con un agente.
- **Las confirmaciones y los gates son registros, no firmas.** La CLI no verifica quién es cada persona, y quien puede editar el workspace puede editar sus registros. Usá Git con commits firmados y revisiones si necesitás probar la autoría.
- **Los checksums detectan descargas corruptas.** `SHA256SUMS` se publica con cada release, pero no está firmado.
