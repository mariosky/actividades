# Diseño

## Objetivos de aprendizaje

- Comprender qué es una enumeración con banderas.
- Saber cómo definir una enumeración con banderas.
- Saber cómo verificar si una bandera está activada en un valor de enum.
- Saber cómo activar una bandera en un valor de enum.
- Saber cómo desactivar una bandera en un valor de enum.
- Saber que el tipo subyacente de un enum puede cambiarse.
- Saber cómo usar operadores bit a bit para manipular bits.

## Fuera de alcance

Como este es un ejercicio avanzado, no hay temas de enums que debamos excluir explícitamente.

## Conceptos

- `flag-enums`: saber cómo definir un enum con banderas; saber cómo agregar, quitar o verificar banderas; saber cómo cambiar el tipo subyacente de un enum.
- `attributes`: saber cómo anotar el enum con el atributo `[Flags]`.

## Prerrequisitos

Los conceptos prerrequisito de este ejercicio son:

- `enums`: saber cómo definir un `enum`.
- `bit-manipulation`: saber cómo usar operadores bit a bit para manipular bits.
- `integers`: conocer otros tipos enteros además de `int` y los literales enteros binarios.

## Representer

Este ejercicio no requiere lógica específica de representación para agregarse al [representer][representer].

## Analyzer

Este ejercicio podría beneficiarse de un [analyzer][analyzer] que comente sobre:

- Sugerir usar `byte` como tipo subyacente del enum si no se especificó uno de forma explícita.

[analyzer]: https://github.com/exercism/csharp-analyzer
[representer]: https://github.com/exercism/csharp-representer
[docs.microsoft.com-enumeration-types-as-bit-flags]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/enumeration-types#enumeration-types-as-bit-flags
[docs.microsoft.com-bitwise-and-shift-operators]: https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/operators/bitwise-and-shift-operators
[docs.microsoft.com-switch-keyword]: https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/switch
[docs.microsoft.com-binary-notation]: https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/integral-numeric-types#integer-literals
[docs.microsoft.com-flagsattribute]: https://docs.microsoft.com/en-us/dotnet/api/system.flagsattribute
[alanzucconi.com-enum-flags-and-bitwise-operators]: https://www.alanzucconi.com/2015/07/26/enum-flags-and-bitwise-operators/
[concept-bitwise-manipulation]: https://github.com/exercism/v3/blob/main/reference/concepts/bitwise_manipulation.md
