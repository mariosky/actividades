# Instrucciones

En este ejercicio vas a procesar líneas de log.

Cada línea de log es una cadena con el siguiente formato: `"[<LEVEL>]: <MESSAGE>"`.

Hay tres niveles de log distintos:

- `INFO`
- `WARNING`
- `ERROR`

Tienes tres tareas, y en cada una recibirás una línea de log para hacer algo con ella.

## 1. Obtén el mensaje de una línea de log

Implementa el método (_static_) `LogLine.Message()` para regresar el mensaje de una línea de log:

```csharp
LogLine.Message("[ERROR]: Invalid operation")
// => "Invalid operation"
```

Debe eliminarse cualquier espacio en blanco al inicio o al final:

```csharp
LogLine.Message("[WARNING]:  Disk almost full\r\n")
// => "Disk almost full"
```

## 2. Obtén el nivel de una línea de log

Implementa el método (_static_) `LogLine.LogLevel()` para regresar el nivel del log, y debe hacerlo en minúsculas:

```csharp
LogLine.LogLevel("[ERROR]: Invalid operation")
// => "error"
```

## 3. Reformatea una línea de log

Implementa el método (_static_) `LogLine.Reformat()` que reformatea la línea de log, colocando primero el mensaje y después el nivel entre paréntesis:

```csharp
LogLine.Reformat("[INFO]: Operation completed")
// => "Operation completed (info)"
```
