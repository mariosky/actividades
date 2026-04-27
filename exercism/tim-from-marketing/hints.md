# Pistas

## 1. Imprime un gafete para una persona empleada

- La [interpolación de cadenas][string-interpolation] te permite formatear el gafete de forma concisa.
- Existe un [método integrado para convertir una cadena a mayúsculas][toupper].

## 2. Imprime un gafete para una persona empleada nueva

- Debes comprobar si el ID es `null` antes de usarlo.
- [Este tutorial][nullable-types-tutorial] explica con más detalle cómo trabajar con tipos por valor anulables.

## 3. Imprime un gafete para la persona dueña

- Debes comprobar si el departamento es `null` antes de usarlo.
- [Este tutorial][nullable-reference-types-tutorial] explica con más detalle cómo trabajar con tipos por referencia anulables.
- El [operador condicional nulo][null-conditional-operator] puede simplificar la llamada a un miembro sobre un valor anulable.
- El [operador de coalescencia nula][null-coalescing-operator] puede simplificar el retorno de un valor alternativo cuando un valor anulable es `null`.

[string-interpolation]: https://csharp.net-tutorials.com/operators/the-string-interpolation-operator/
[null-coalescing-operator]: https://csharp.net-tutorials.com/operators/the-null-coalescing-operator/
[null-conditional-operator]: https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/operators/conditional-operator
[nullable-types-tutorial]: https://csharp.net-tutorials.com/data-types/nullable-types/
[nullable-reference-types-tutorial]: https://docs.microsoft.com/en-us/archive/msdn-magazine/2018/february/essential-net-csharp-8-0-and-nullable-reference-types
[toupper]: https://docs.microsoft.com/en-us/dotnet/api/system.string.toupper
