# Demostración del ciclo de sesión

[English](README.md)

Desde un checkout de F.I.E.L.D., ejecutá:

```sh
./scripts/session-demo.sh
```

El script crea un workspace sintético temporal, inicializa en inglés el adaptador de archivo de instrucciones de Codex, registra una tarea acotada y un handoff, retoma el workspace y después elimina solo su propio directorio temporal. No llama a modelos ni APIs y no usa datos de clientes.
