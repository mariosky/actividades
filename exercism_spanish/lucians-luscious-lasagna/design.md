# Diseño

## Objetivos de aprendizaje

- Saber qué es una variable.
- Saber cómo definir una variable.
- Saber cómo actualizar una variable.
- Saber cómo usar inferencia de tipos para variables.
- Saber cómo definir un método.
- Saber cómo regresar un valor desde un método.
- Saber cómo llamar un método.
- Saber que los métodos deben definirse dentro de clases.
- Saber qué hace el modificador de acceso `public`.
- Saber qué hace el modificador `static`.
- Saber cómo definir un entero.
- Saber cómo usar operadores matemáticos con enteros.
- Saber cómo definir comentarios de una línea y multilínea.

## Fuera de alcance

- Naming rules for identifiers
- Generic values
- Memory and performance characteristics
- Method overloads
- Nested methods
- Lambda's
- Named parameters
- Optional parameters
- Classes
- Organizing methods in namespaces
- Visibility

## Conceptos

- `basics`: saber qué es una variable; saber cómo definirla y actualizarla; saber cómo usar inferencia de tipos; saber cómo definir un método; saber cómo regresar un valor desde un método; saber cómo llamar métodos; saber que los métodos deben definirse dentro de clases; conocer los modificadores `public` y `static`; saber cómo definir enteros; saber cómo usar operadores matemáticos con enteros; saber cómo definir comentarios de una línea y multilínea. Incluye los subconceptos `type-inference`, `return-values`, `mutation`, `functions`, `comments`, `scoping` y `variables`.

## Prerrequisitos

There are no prerequisites.

## Analyzer

Este ejercicio podría beneficiarse de las siguientes reglas agregadas al [analyzer][analyzer]:

- Verificar que el método `RemainingMinutesInOven()` llame al método `ExpectedMinutesInOven()`.
- Verificar que el método `ElapsedTimeInMinutes()` llame al método `PreparationTimeInMinutes()`.

[analyzer]: https://github.com/exercism/csharp-analyzer
