# Introducción

## Limpieza de recursos

Si una clase implementa la interfaz `IDisposable`, entonces su método `Dispose()` debe llamarse cuando una instancia deja de ser necesaria. Esto normalmente se hace desde una cláusula `catch` o `finally`, o desde el propio `Dispose()` de algún llamador. `Dispose()` ofrece una oportunidad para liberar recursos no administrados, como objetos del sistema operativo, y restablecer el estado interno de recursos administrados.
