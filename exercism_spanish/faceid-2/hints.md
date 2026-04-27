# Pistas

## General

- [Equality][equality]: cómo funcionan las comparaciones de igualdad en C#, incluyendo igualdad por referencia y por valor.
- [HashCode][hash-code]: cómo crear y combinar códigos hash.
- [GetHashCode][get-hash-code]: documentación de la API.
- [HashSet][hash-set]: documentación de la API.

## 1. Asegura que los rasgos faciales coincidan

Comparar tipos por referencia por valor se explica con detalle en este [artículo][value-equality].

## 2. Autentica al administrador del sistema

Aquí solo necesitas aplicar lo aprendido en la tarea 1 de manera recursiva y directa.

## 3. Registra nuevas identidades

La forma más natural y eficiente de manejar una colección de valores únicos es con un [hash set][hash-set]. Si llegas a tener problemas donde las pruebas pasan localmente pero fallan en otra parte, prueba usar miembros de instancia en lugar de miembros `static` dentro de `Authenticator`.

## 4. Evita autenticar identidades no válidas

Considera el método [`HashSet<T>.Contains()`][hash-set-contains]. Si llegas a tener problemas donde las pruebas pasan localmente pero fallan en otra parte, prueba usar miembros de instancia en lugar de miembros `static` dentro de `Authenticator`.

## 5. Agrega diagnósticos para detectar múltiples intentos de autenticación

Esta [documentación][reference-equality] aborda la comparación de instancias en lugar de valores.

[equality]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/statements-expressions-operators/equality-comparisons
[hash-set]: https://docs.microsoft.com/en-us/dotnet/api/system.collections.generic.hashset-1
[hash-code]: https://docs.microsoft.com/en-us/dotnet/api/system.hashcode
[get-hash-code]: https://docs.microsoft.com/en-us/dotnet/api/system.object.gethashcode
[reference-equality]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/statements-expressions-operators/equality-comparisons#reference-equality
[value-equality]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/statements-expressions-operators/how-to-define-value-equality-for-a-type
[hash-set-contains]: https://docs.microsoft.com/en-us/dotnet/api/system.collections.generic.hashset-1.contains
[exercism-test-runner]: https://exercism.org/docs/building/tooling/test-runners
