# Introducción

## Enums

El tipo `enum` de C# representa un conjunto fijo de constantes con nombre. Su propósito principal es ofrecer una forma segura en tipos de trabajar con constantes numéricas, limitando los valores posibles a un conjunto predefinido. Un enum simple puede definirse así:

```csharp
enum Season
{
    Spring,
    Summer,
    Autumn,
    Winter
}
```

Si no se asignan explícitamente, los miembros de un enum reciben automáticamente valores enteros incrementales, comenzando en cero. También es posible asignar valores de forma explícita:

```csharp
enum Answer
{
    Maybe = 1,
    Yes = 3,
    No = 5
}
```
