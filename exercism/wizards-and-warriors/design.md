# Diseño

## Objetivos de aprendizaje

- Saber qué es la herencia.
- Saber cómo heredar de una clase.
- Saber que todos los tipos heredan de `object`.
- Saber qué son las clases abstractas y `sealed`.
- Saber qué son los métodos abstractos y virtuales.
- Saber cómo sobrescribir métodos.
- Conocer el modificador de visibilidad `protected`.

## Fuera de alcance

- Extender tipos mediante extension methods.

## Conceptos

- `inheritance`: saber qué es la herencia; saber cómo heredar de una clase; saber que todos los tipos heredan de `object`; saber qué son las clases abstractas y `sealed`; saber qué son los métodos abstractos y virtuales; saber cómo sobrescribir métodos; conocer el modificador `protected`.

## Prerrequisitos

- `classes`: saber trabajar con clases.
- `constructors`: saber trabajar con constructores.
- `strings`: saber hacer interpolación básica de cadenas.
- `boolean`: saber usar lógica booleana.
- `if-statements`: saber hacer lógica condicional.

## Analyzer

This exercise could benefit from the following rules added to the [analyzer][analyzer]:

- Verify that the constructor of the `Character` class uses the `protected` modifier.
- Verify that the various fields used (hit points, spell prepared and potion drunk) use the `private` modifier.

[analyzer]: https://github.com/exercism/csharp-analyzer
