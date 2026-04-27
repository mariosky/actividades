# Introducción

## Números

En C# hay dos tipos de números muy comunes:

- Enteros: números sin dígitos después del separador decimal. Algunos ejemplos son `-6`, `0`, `1`, `25`, `976` y `500000`.
- Números de punto flotante: números con cero o más dígitos después del separador decimal. Algunos ejemplos son `-2.4`, `0.1`, `3.14`, `16.984025` y `1024.0`.

Los dos tipos numéricos más comunes en C# son `int` y `double`. Un `int` es un entero de 32 bits y un `double` es un número de punto flotante de 64 bits.

La aritmética se realiza con los operadores aritméticos estándar. Los números pueden compararse con los operadores de comparación numérica y con los operadores de igualdad (`==`) y desigualdad (`!=`).

C# tiene dos tipos de conversiones numéricas:

1. Conversiones implícitas: no se pierde información y no se requiere sintaxis adicional.
2. Conversiones explícitas: podría perderse información y se requiere sintaxis adicional en forma de _cast_.

Como un `int` tiene menos precisión que un `double`, convertir de `int` a `double` es seguro y por eso se considera una conversión implícita. En cambio, convertir de `double` a `int` puede implicar pérdida de datos, así que requiere una conversión explícita.

```csharp
int softCool = 1358938113;
double notLost = 4.8151623;

// conversión implícita: no hay pérdida de información
double macDebug = softCool;         // 1358938113.0

// conversión explícita: puede haber pérdida de información
int somethingLost = (int)notLost;   // 4
```

## Instrucciones `if`

En este ejercicio necesitas ejecutar lógica de forma condicional. La forma más común de hacerlo en C# es con una instrucción `if/else`:

```csharp
int x = 6;

if (x == 5)
{
    // Ejecuta esta lógica si x es igual a 5
}
else if (x > 7)
{
    // Ejecuta esta lógica si x es mayor que 7
}
else
{
    // Ejecuta esta lógica en cualquier otro caso
}
```

La condición de una instrucción `if` debe ser de tipo `bool`. C# no tiene el concepto de valores _truthy_.
