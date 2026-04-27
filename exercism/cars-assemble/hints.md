# Pistas

## General

- [Tutorial de números][numbers].

## 1. Calcula la tasa de éxito

- Puedes determinar la tasa de éxito con una [estructura condicional][if-statement].

## 2. Calcula la tasa de producción por hora

- Usa el método `AssemblyLine.SuccessRate()` que escribiste antes para determinar la tasa de éxito.
- C# permite multiplicar dos tipos numéricos distintos, como `int` y `double`.
  El resultado se devolverá automáticamente en el tipo "más grande".
- Los números pueden compararse usando los [operadores de comparación][comparison-operators] y los [operadores de igualdad][equality-operators].

## 3. Calcula la cantidad de autos funcionales producidos por minuto

- Aunque un `int` puede convertirse automáticamente a `double`, la conversión inversa no ocurre sola.
  Esto se debe a que `int` tiene menos precisión que `double`, así que hace falta redondear, y además el rango representable por `int` es más pequeño.
  Para forzar esa conversión, puedes usar uno de los métodos de la clase [`Convert`][convert-class] o hacer un [cast a `int`][cast-int].

[convert-class]: https://docs.microsoft.com/en-us/dotnet/api/system.convert
[cast-int]: https://www.dotnetperls.com/cast-int
[numbers]: https://docs.microsoft.com/en-us/dotnet/csharp/tutorials/intro-to-csharp/numbers-in-csharp-local
[if-statement]: https://csharp.net-tutorials.com/control-structures/if-statement/
[comparison-operators]: https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/operators/comparison-operators
[equality-operators]: https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/operators/equality-operators
