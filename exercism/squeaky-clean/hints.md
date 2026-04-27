# Pistas

## 1. Reemplaza cualquier espacio con guiones bajos

- [Este tutorial][chars-tutorial] es útil.
- La documentación de referencia de `char` está [aquí][chars-docs].
- Puedes obtener `char` de una cadena de la misma manera que elementos de un arreglo.
- Debes usar un [`StringBuilder`][string-builder] para construir la cadena de salida.
- Revisa [este método][iswhitespace] para detectar espacios. Recuerda que es un método estático.
- Los literales `char` se escriben entre comillas simples.

## 2. Reemplaza caracteres de control con la cadena en mayúsculas "CTRL"

- Revisa [este método][iscontrol] para comprobar si un carácter es de control.

## 3. Convierte kebab-case a camelCase

- Revisa [este método][toupper] para convertir un carácter a mayúscula.

## 4. Omite letras griegas minúsculas

- Los `char` admiten los operadores predeterminados de igualdad y comparación.

[chars-docs]: https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/char
[chars-tutorial]: https://csharp.net-tutorials.com/data-types/the-char-type/
[string-builder]: https://docs.microsoft.com/en-us/dotnet/api/system.text.stringbuilder
[iswhitespace]: https://docs.microsoft.com/en-us/dotnet/api/system.char.iswhitespace
[iscontrol]: https://docs.microsoft.com/en-us/dotnet/api/system.char.iscontrol
[toupper]: https://docs.microsoft.com/en-us/dotnet/api/system.char.toupper
[equality]: https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/operators/equality-operators
[comparison]: https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/operators/comparison-operators
