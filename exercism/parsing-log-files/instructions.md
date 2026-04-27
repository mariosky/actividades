# Instrucciones

Este ejercicio trata sobre el análisis de archivos de log.

Después de una revisión de seguridad reciente, te pidieron limpiar los archivos de log archivados de la organización.

Se garantiza que todas las cadenas que se pasan a los métodos son distintas de `null` y no tienen espacios al inicio ni al final.

## 1. Identifica líneas de log corruptas

Necesitas darte una idea de cuántas líneas de log en tu archivo no cumplen con los estándares actuales. Crees que una prueba sencilla basta para revelar si una línea es válida. Para considerarse válida, una línea debe comenzar con una de estas cadenas:

- [TRC]
- [DBG]
- [INF]
- [WRN]
- [ERR]
- [FTL]

Implementa el método `LogParser.IsValidLine()` para regresar `false` si una cadena no es válida y `true` en caso contrario.

```csharp
var lp = new LogParser();
lp.IsValidLine("[ERR] A good error here");
// => true
lp.IsValidLine("Any old [ERR] text");
// => false
lp.IsValidLine("[BOB] Any old text");
// => false
```

## 2. Divide una línea de log

Un nuevo equipo se unió a la organización, y descubres que sus archivos de log usan un separador extraño para los "campos". En lugar de algo sensato como `:`, usan cadenas como `<--->` o `<=>`, en realidad cualquier cadena cuyo primer carácter sea `<`, cuyo último carácter sea `>`, y que entre ambos contenga cualquier combinación de los caracteres `^`, `*`, `=` y `-`.

Implementa el método `LogParser.SplitLogLine()` que recibe una línea y regresa un arreglo de cadenas, donde cada una contiene un campo.

```csharp
var lp = new LogParser();
lp.SplitLogLine("Section 1<===>Section 2<^-^>Section 3");
// => {"Section 1", "Section 2", "Section 3"}
```

## 3. Cuenta cuántas líneas contienen una contraseña entre comillas

El equipo necesita saber cuántas contraseñas aparecen dentro de texto entre comillas, para revisarlas manualmente.

Implementa el método `LogParser.CountQuotedPasswords()` para dar una idea de la escala del trabajo manual.

Identifica líneas donde la cadena literal `"password"`, en cualquier combinación de mayúsculas y minúsculas, esté rodeada por comillas.
Debes considerar que puede haber contenido adicional entre las comillas antes y después de `"password"`.

Las líneas pasadas a esta rutina pueden ser válidas o no según la tarea 1. Deben procesarse de la misma manera, sin importar si son válidas o no.

```csharp
string lines =
    "[INF] passWord " + Environment.NewLine + // contains 'password' but not surrounded by quotation marks
    "\"passWord\"" + Environment.NewLine + // count this one
    "[INF] User saw error message \"Unexpected Error\" on page load." + Environment.NewLine + //does not contain 'password'
    "[INF] \"The secret password was added by the user\""; // count this one

var lp = new LogParser();
lp.CountQuotedPasswords(lines);
// => 2
```

## 4. Elimina artefactos del log

Descubriste que cierto procesamiento previo ha ido insertando por todo el log el texto `"end-of-line"` seguido de un número de línea, sin espacio intermedio.

Implementa el método `LogParser.RemoveEndOfLineText()` para recibir una cadena, eliminar ese texto y regresar una cadena "limpia".

Las líneas que no contengan ese texto deben regresarse sin cambios.

Solo elimina la cadena correspondiente a end-of-line. No intentes ajustar los espacios en blanco.

```csharp
var lp = new LogParser();
lp.RemoveEndOfLineText("[INF] end-of-line23033 Network Failure end-of-line27");
// => "[INF]  Network Failure "
```

## 5. Lista líneas con contraseñas extremadamente débiles

Antes de borrar las contraseñas del archivo, necesitas listar las instancias donde las contraseñas comienzan con el texto `"password"`.

Implementa el método `LogParser.ListLinesWithPasswords()` para mostrar la contraseña problemática seguida de la línea completa.

Las líneas con contraseñas entre comillas ya fueron removidas y debes procesar las líneas sin importar si son válidas según la tarea 1.

Las líneas que contengan una contraseña problemática deben regresarse con el prefijo `"<password>: "`.

Las líneas que no contengan una contraseña problemática deben regresarse con el prefijo `"--------: "`.

```csharp
var lp = new LogParser();
lp.ListLinesWithPasswords(new string[] {"my passwordsecret is great"});
// => "passwordsecret: my passwordsecret is great"
lp.ListLinesWithPasswords(new string[] {"my password secret"});
// => {"--------: my password secret"}

```
