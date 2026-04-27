# Introducción

## Atributos

Un [`Attribute` de C#](https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/concepts/attributes/) permite decorar una declaración para asociarle metadata: una clase, un método, un enum, un campo, una propiedad o cualquier otra [declaración compatible](https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/concepts/attributes/#attribute-targets).

Puedes aplicar un atributo agregándolo en la línea anterior a la declaración, por ejemplo con `ClassAttribute` y `FieldAttribute`:

```csharp
[Class]
class MyClass
{
    [Field]
    int myField;
}
```

Esta metadata declarativa solo agrega información estructurada adicional al código y no modifica su comportamiento por sí sola, pero otras partes del programa pueden usarla para cambiar cómo se comporta su destino o para agregar, cambiar, quitar o restringir funcionalidades.

Hay muchos [atributos predefinidos y reservados](https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/attributes/general#conditional-attribute), por ejemplo: `Flags`, `Obsolete`, `Conditional` y `Experimental`. Cada uno tiene un significado específico que puedes consultar en la documentación de C#. Nota que el nombre completo de un atributo como [`Flags`](https://docs.microsoft.com/en-us/dotnet/api/system.flagsattribute) tiene la forma `<Name>Attribute`, por ejemplo `FlagsAttribute`.

## Enums con banderas

El tipo [`enum` de C#](https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/enum) representa un conjunto fijo de constantes con nombre.

Normalmente, un miembro de un `enum` solo representa exactamente una de esas constantes. Sin embargo, a veces es útil representar más de una al mismo tiempo. Para eso, puedes anotar el `enum` con el atributo [`Flags`](https://docs.microsoft.com/en-us/dotnet/api/system.flagsattribute).

Un enum con banderas puede definirse así, usando notación binaria `0b`:

```csharp
[Flags]
enum PhoneFeatures
{
    Call = 0b00000001,
    Text = 0b00000010
}
```

Una instancia de `PhoneFeatures` cuyo valor es `0b00000011` tiene activadas las banderas `Call` y `Text`.

De forma predeterminada, los miembros de un enum usan el tipo `int`. También puedes usar otro tipo entero especificándolo en la declaración:

```csharp
[Flags]
enum PhoneFeatures : byte
{
    Call = 0b00000001,
    Text = 0b00000010
}
```
