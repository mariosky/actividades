# Diseño

## Objetivos de aprendizaje

- Saber qué es la sobrecarga de métodos.
- Saber cómo definir métodos sobrecargados.
- Saber cuáles son las limitaciones de la sobrecarga de métodos.
- Saber cómo definir parámetros opcionales.
- Saber cómo pasar argumentos nombrados.

## Fuera de alcance

- Resolución de sobrecargas.

## Conceptos

- `method-overloading`: saber qué es la sobrecarga de métodos; saber cómo definir métodos sobrecargados; saber sus limitaciones.
- `optional-parameters`: saber cómo definir parámetros opcionales.
- `named-arguments`: saber cómo usar argumentos nombrados.

## Prerrequisitos

- `classes`: saber cómo definir métodos en clases.
- `constructors`: saber cómo definir constructores en clases.
- `properties`: saber cómo trabajar con propiedades.
- `enums`: saber cómo usar enumeraciones.
- `strings`: saber cómo formatear cadenas.
- `basics`: saber cómo trabajar con enteros.

## Analyzer

This exercise could benefit from the following rules added to the [analyzer][analyzer]:

- Verify that the `Describe()` methods take take both a `Character` and `Destination` can be replaced with a single method that uses a default value for the `TravelMethod` parameter.

[analyzer]: https://github.com/exercism/csharp-analyzer
