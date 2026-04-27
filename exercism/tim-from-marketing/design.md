# Diseño

## Objetivos de aprendizaje

- Saber que existe el literal `null`.
- Saber qué es una `NullReferenceException` y cuándo se lanza.
- Saber cómo comparar un valor con `null`.
- Saber la diferencia entre tipos por valor y por referencia respecto a nullabilidad, en especial antes de C# 8.0.
- Saber cómo definir tipos por referencia y por valor anulables.
- Conocer los operadores relacionados con `null` (`!`, `?`, `??`).
- Conocer la comprobación básica de nulidad realizada por el compilador.

## Fuera de alcance

- Atributos de nulidad.
- Discusión a fondo sobre la comprobación de nulidad del compilador.
- Habilitar la comprobación de nulidad de C# 8.
- Casting con `as` o `is`, o uso de pattern matching.

## Conceptos

- `nullability`: saber que existe el literal `null`; saber qué es una `NullReferenceException` y cuándo se lanza; saber cómo comparar un valor con `null`; saber la diferencia entre tipos por valor y por referencia respecto a nullabilidad; saber cómo definir tipos anulables por referencia y por valor; conocer los operadores relacionados con `null`; conocer la comprobación básica de nulidad del compilador.
- `null-coalescing`: saber la sintaxis y el comportamiento del operador de coalescencia nula (`??`).
- `null-conditional`: saber la sintaxis y el comportamiento del operador condicional nulo (`?.`).
- `null-forgiving`: saber la sintaxis y el comportamiento del operador null-forgiving (`!`); saber usarlo con criterio.
- `nullable-values`: conocer primitivas anulables y estructuras anulables.

## Prerrequisitos

- `strings`: las cadenas se compararán con `null` y se usarán métodos básicos de `string`.
- `basics`: se compararán enteros con `null`, se harán operaciones aritméticas con enteros y se introducirán variables.
- `if-statements`: usar una sentencia condicional.
- `memory-allocation`: se usarán tipos por referencia y por valor en variantes anulables y no anulables.

[null-keyword]: https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/null
