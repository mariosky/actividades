# Instrucciones

En este ejercicio vas a procesar líneas de log.

Cada línea de log es una cadena con el siguiente formato: `"[<LEVEL>]: <MESSAGE>"`.

Hay tres niveles de log distintos:

- `INFO`
- `WARNING`
- `ERROR`

Tienes varias tareas, y en cada una recibirás una línea de log para hacer algo con ella.

## 1. Permite obtener la cadena que aparece después de un delimitador

Al revisar los logs del último mes, notas que el mensaje de prueba siempre aparece después de una subcadena específica. Como anticipas que pronto tendrás que extraer ese mensaje, decides crear un método auxiliar para ayudarte.

Implementa el método de extensión (_static_) `LogAnalysis.SubstringAfter()`, que recibe un delimitador en forma de cadena y regresa la subcadena que aparece después de él.

```csharp
var log = "[INFO]: File Deleted.";
log.SubstringAfter(": "); // => returns "File Deleted."
```

## 2. Permite obtener la cadena entre dos delimitadores

Después notas que el nivel del log siempre se encuentra entre corchetes, es decir, entre `[` y `]`. Como también anticipas que pronto necesitarás extraer ese nivel, decides crear otro método auxiliar.

Implementa el método de extensión (_static_) `LogAnalysis.SubstringBetween()` que recibe dos delimitadores y regresa la subcadena que está entre ellos.

```csharp
var log = "[INFO]: File Deleted.";
log.SubstringBetween("[", "]"); // => returns "INFO"
```

## 3. Obtén el mensaje de una línea de log

Implementa el método de extensión (_static_) `LogAnalysis.Message()` para regresar el mensaje contenido en una línea de log.

```csharp
var log = "[ERROR]: Missing ; on line 20.";
log.Message(); // => returns "Missing ; on line 20."
```

## 4. Obtén el nivel de una línea de log

Implementa el método de extensión (_static_) `LogAnalysis.LogLevel()` para regresar el nivel del log.

```csharp
var log = "[ERROR]: Missing ; on line 20.";
log.LogLevel(); // => returns "ERROR"
```
