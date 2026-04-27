# Introducción

## Instrucciones `switch`

Wikipedia describe una instrucción `switch` como "un mecanismo de control de selección que permite que el valor de una variable o expresión cambie el flujo de control de un programa".

Este mecanismo involucra las palabras clave `switch`, `case`, `break` y `default`.

En su forma más simple, prueban una expresión primitiva o de tipo `string` y toman una decisión basada en su valor. Por ejemplo:

```csharp
string direction = GetDirection();
switch (direction)
{
    case "left":
        GoLeft();
        break;
    case "right":
        GoRight();
        break;
    default:
        MarkTime();
        break;
}
```

En sus formas más avanzadas, introducen down casting con `case <Type> <variable>:` y guardas usando `when`.

```csharp
Animal animal = GetAnimal();

switch (animal)
{
    case Dog canine:
    case Coyote canine:
        canine.Bark();
        break;
    case Cat cat when cat.HasOnly8Lives():
        cat.IsCareful();
        cat.Meow();
        break;
    case Cat cat:
        cat.Meow();
        break;
}
```
