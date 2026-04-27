# Introducción

## Overflow

El overflow aritmético ocurre cuando un cálculo, por ejemplo una operación aritmética o una conversión de tipo, produce un valor mayor que la capacidad del tipo que debe recibirlo.

Las expresiones de tipo `int` y `long`, junto con sus equivalentes sin signo, harán wrap-around silenciosamente en estas circunstancias.

El comportamiento de los cálculos enteros puede modificarse usando la palabra clave `checked`. Cuando ocurre un overflow dentro de un bloque `checked`, se lanza una instancia de `OverflowException`.

```csharp
int one = 1;
checked
{
    int expr = int.MaxValue + one;   // OverflowException is thrown
}

// or

int expr2 = checked(int.MaxValue + one);     // OverflowException is thrown
```

Las expresiones de tipo `float` y `double` tomarán un valor especial de infinito.

Las expresiones de tipo `decimal` lanzarán una instancia de `OverflowException`.
