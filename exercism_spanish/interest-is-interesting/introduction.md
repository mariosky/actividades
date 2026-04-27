# Introducción

## Números de punto flotante

Un número de punto flotante es un número con cero o más dígitos después del separador decimal. Algunos ejemplos son `-2.4`, `0.1`, `3.14`, `16.984025` y `1024.0`.

Distintos tipos de punto flotante pueden almacenar diferentes cantidades de dígitos después del separador decimal; a eso se le llama precisión.

C# tiene tres tipos de punto flotante:

- `float`: 4 bytes (~6-9 digits precision). Written as `2.45f`.
- `double`: 8 bytes (~15-17 digits precision). This is the most common type. Written as `2.45` or `2.45d`.
- `decimal`: 16 bytes (28-29 digits precision). Normally used when working with monetary data, as its precision reduces the chance of rounding errors. Written as `2.45m`.

Como puede verse, cada tipo puede almacenar una cantidad distinta de dígitos. Por ejemplo, si intentas guardar PI en un `float`, solo se almacenarán aproximadamente las primeras 6 cifras decimales, redondeando la última.

## Ciclos `while`

En este ejercicio es probable que quieras usar un ciclo. Hay varias formas de escribir ciclos en C#, pero aquí el más apropiado es `while`:

```csharp
int x = 23;

while (x > 10)
{
    // Execute logic if x > 10
    x = x - 2;
}
```

## Ciclos `do while`

Si el código dentro del ciclo debe ejecutarse al menos una vez, puedes usar un ciclo `do`/`while`:

```csharp
int x = 23;

do
{
    // Execute body, repeating only if x > 10
    x = x - 2;
} while (x > 10);
```
