# Diseño

## Objetivos de aprendizaje

- Saber cómo verificar igualdad y desigualdad.
- Saber que la igualdad funciona por defecto para tipos valor y tipos por referencia.
- Saber cómo personalizar comparaciones de igualdad usando `Equals` y `GetHashCode()`.
- Conocer las interfaces `IEquatable<T>` e `IEqualityComparer<T>` y cómo implementarlas, al menos a nivel de discusión.
- Saber cómo usar `System.Collections.Generic.HashSet` y cuál es su relación con `GetHashCode()`.

## Fuera de alcance

- Collection equality.
- `struct` equality
- Equality of primitives

## Conceptos

Los conceptos de este ejercicio son:

- `equality`: saber cómo verificar igualdad y desigualdad; saber cómo se diferencia la igualdad por referencia de la igualdad estructural; saber que la igualdad funciona por defecto para tipos valor y por referencia; saber cómo personalizar comparaciones con `Equals` y `GetHashCode()`; conocer las interfaces `IEquatable<T>` e `IEqualityComparer<T>`.
- `sets`: saber cómo usar `HashSet<T>` tal como lo ofrece la BCL de .NET; entender su relación con `Object.GetHashCode()` y las características de rendimiento de los conjuntos hash.
- `marker-interfaces`: saber qué es una marker interface y conocer algunas comunes.

## Prerrequisitos

Los conceptos prerrequisito de este ejercicio son:

- `generic-types`: necesarios para entender la interfaz `IEquatable<T>`.
- `interfaces`: saber cómo implementar interfaces.
- `inheritance`: saber que todos los tipos derivan de `object`.
- `classes`: saber cómo definir y trabajar con clases.
- `lists`: saber cómo luce una colección y cómo suele usarse.
- `explicit-casts`: `object -> T`.
