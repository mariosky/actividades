# Instrucciones

En este ejercicio vas a procesar líneas de log.

Cada línea de log es una cadena con el siguiente formato: `"[<LVL>]: <MESSAGE>"`.

Estos son los distintos niveles de log:

- `TRC` (trace)
- `DBG` (debug)
- `INF` (info)
- `WRN` (warning)
- `ERR` (error)
- `FTL` (fatal)

Tienes tres tareas.

## 1. Interpreta el nivel de log

Define un enum `LogLevel` que tenga seis elementos correspondientes a los niveles de log anteriores.

- `Trace`
- `Debug`
- `Info`
- `Warning`
- `Error`
- `Fatal`

Después, implementa el método (_static_) `LogLine.ParseLogLevel()` para interpretar el nivel de log de una línea:

```csharp
LogLine.ParseLogLevel("[INF]: File deleted")
// => LogLevel.Info
```

## 2. Maneja niveles de log desconocidos

Desafortunadamente, algunas líneas de log tienen un nivel desconocido. Para manejarlas correctamente, agrega un elemento `Unknown` al enum `LogLevel`, que debe regresarse cuando se detecte un nivel no reconocido:

```csharp
LogLine.ParseLogLevel("[XYZ]: Overly specific, out of context message")
// => LogLevel.Unknown
```

## 3. Convierte una línea de log a formato corto

El nivel de una línea de log es algo extenso. Para reducir el espacio en disco, se definió un formato corto: `"[<ENCODED_LEVEL>]:<MESSAGE>"`.

El nivel codificado es un mapeo simple del nivel de log a un número:

- `Unknown` - `0`
- `Trace` - `1`
- `Debug` - `2`
- `Info` - `4`
- `Warning` - `5`
- `Error` - `6`
- `Fatal` - `42`

Implementa el método (_static_) `LogLine.OutputForShortLog()` que pueda producir este formato corto:

```csharp
LogLine.OutputForShortLog(LogLevel.Error, "Stack overflow")
// => "6:Stack overflow"
```
