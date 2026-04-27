# Pistas

## General

- [Readonly fields][readonly-fields]: cómo definir un campo `readonly`.
- [Constants][constants]: cómo definir constantes.

## 1. Marca como `const` los campos y propiedades apropiados

- Las constantes en C# se explican [aquí][constants].

## 2. Marca como `readonly` los campos apropiados

- Los campos de solo lectura se explican [aquí][readonly-fields].

## 3. Quita el accesor `set` o hazlo `private` en donde corresponda

- Este [artículo][properties] explica las propiedades en C#.

## 4. Asegura que no se pueda alterar el administrador

- Revisa [esta explicación][defensive-copying] sobre el patrón y el propósito de las copias defensivas.

## 5. Asegura que no se pueda alterar la información de los desarrolladores

- Los diccionarios de solo lectura se explican [aquí][readonly-dictionaries].

[readonly-fields]: https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/readonly#readonly-field-example
[constants]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/constants
[properties]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/properties
[defensive-copying]: https://www.informit.com/articles/article.aspx?p=31551&seqNum=2
[readonly-dictionaries]: https://docs.microsoft.com/en-us/dotnet/api/system.collections.objectmodel.readonlydictionary-2
