# Introducción

## Formateo de cadenas

En C#/.NET hay dos mecanismos principales para formatear cadenas: `String.Format()` y la interpolación de cadenas.

### Formateo compuesto

`String.Format()` recibe una cadena, llamada en la documentación un _composite format_, que contiene texto fijo y marcadores de posición, también llamados format items, además de una cantidad variable de argumentos. El valor de retorno resuelve cada format item usando el argumento correspondiente y combina los valores resultantes con el texto fijo.

```csharp
string.Format("I had {0} bitcoins on {1}, the day I forgot my password.", 55.5, new DateTime(2010, 2, 25));
// => "I had 55.5 bitcoins on 2/25/2010 00:00:00, the day I forgot my password." - US settings
```

Este mecanismo se conoce técnicamente como _composite formatting_.

### Interpolación de cadenas

Las cadenas interpoladas comienzan con `$` e incluyen expresiones en tiempo de ejecución encerradas entre llaves. El format item tiene la siguiente sintaxis: `$"{<interpolationExpression>}"`. Con esto se evita tener una lista separada de argumentos. El resultado es funcionalmente equivalente a usar `String.Format()`.

```csharp
var loadsOf = 55.5;
var thatDay = new DateTime(2010, 2, 25);
$"I had {loadsOf} bitcoins on {thatDay}, the day I forgot my password."
// => "I had 55.5 bitcoins on 2/25/2010 00:00:00, the day I forgot my password." - US settings
```

### Format items

El texto entre llaves, ya sea un marcador de posición en el formateo compuesto o una expresión interpolada en interpolación de cadenas, se conoce como _format item_.

Un format item puede tener hasta 3 partes. La primera es la expresión obligatoria o el marcador de argumento, como en los ejemplos anteriores. Además, puede incluir una alineación opcional, introducida con una coma `,`, y una _format string_ opcional, introducida con dos puntos `:`.

`{<interpolationExpression>[,<alignment>][:<formatString>]}`

La _alignment_ especifica la longitud del "campo" donde se colocará el texto, rellenando con espacios a la izquierda si el valor es positivo o a la derecha si es negativo.

La _format string_ especifica la forma del texto de salida, por ejemplo si un número debe incluir separadores de miles o si de un objeto `DateTime` debe mostrarse solo la parte de la fecha.

El siguiente código muestra cómo desplegar la parte de fecha de un objeto `DateTime` y un número de punto flotante en formato exponencial.

```csharp
var loadsOf = 55.5;
var thatDay = new DateTime(2010, 2, 25);
$"I had {loadsOf:E} bitcoins on {thatDay:d}, the day I forgot my password."
// => I had 5.550000E+001 bitcoins on 02/25/2010, the day I forgot my password. - US settings

string.Format(
    "I had {0:E} bitcoins on {1:d}, the day I forgot my password.",
    loadsOf, thatDay)
// => I had 5.550000E+001 bitcoins on 02/25/2010, the day I forgot my password. - US settings
```

Existen formatos estándar y personalizados tanto para números como para fechas. No hay una diferencia esencial entre ambos, salvo que los formatos personalizados te permiten construir tu propia cadena de formato a partir de letras de formato.

### Cultura

Cada hilo tiene una cultura predeterminada, `Thread.CurrentThread.CurrentCulture`, encapsulada en una instancia de `CultureInfo`. La cultura del hilo determina cómo se formatean fechas y números según variaciones regionales, por ejemplo la diferencia entre el formato _DD/MM/YYYY_ del Reino Unido y el _MM/DD/YYYY_ de Estados Unidos.

`CultureInfo` implementa la interfaz `IFormatProvider`, que puede pasarse a ciertas sobrecargas de `String.Format()`. Esto permite reemplazar temporalmente la cultura del hilo.

## Cadenas literales verbatim

Las cadenas verbatim permiten trabajar con cadenas multilínea. Se introducen con `@`.

```csharp
string str = @"
See no wretched
quotes everywhere
";
```
