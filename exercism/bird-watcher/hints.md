# Pistas

## General

- El conteo diario de aves se almacena en un [campo][fields] llamado `birdsPerDay`.
- El conteo diario de aves es un arreglo que contiene exactamente 7 enteros.

## 1. Revisa cuántas aves hubo la semana pasada

- Como este método _no_ depende del conteo de la semana actual, está definido como un [`static method`][static-members].
- Hay [varias formas de definir un arreglo][single-dimensional-arrays].

## 2. Revisa cuántas aves visitaron hoy

- Recuerda que los conteos están ordenados por día, del más antiguo al más reciente, y que el último elemento representa hoy.
- Puedes acceder al último elemento usando su índice fijo, recordando que se empieza a contar desde cero, o calculando el índice a partir del [tamaño del arreglo][array-length].

## 3. Incrementa el conteo de hoy

- Asigna al elemento que representa hoy el valor del conteo de hoy más 1.

## 4. Revisa si hubo un día sin aves visitantes

- La clase `Array` tiene un [método integrado][array-indexof] que regresa el primer índice donde se encuentra el elemento, o `-1` si no se encontró ninguno que coincida.

## 5. Calcula cuántas aves visitaron el jardín durante los primeros días

- Puedes usar una variable para almacenar el conteo de aves visitantes.
- El arreglo puede recorrerse con un ciclo [`for`][for-statement].
- La variable puede actualizarse dentro del ciclo.
- Recuerda: los arreglos se indexan desde `0`.

## 6. Calcula el número de días ocupados

- Puedes usar una variable para almacenar el número de días ocupados.
- El arreglo puede recorrerse con un ciclo [`foreach`][array-foreach].
- La variable puede actualizarse dentro del ciclo.
- Puedes usar una [estructura condicional][if-statement] dentro del ciclo.

[array-foreach]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/arrays/using-foreach-with-arrays
[single-dimensional-arrays]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/arrays/single-dimensional-arrays
[fields]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/fields
[static-members]: https://www.oreilly.com/library/view/programming-c/0596001177/ch04s03.html
[array-indexof]: https://docs.microsoft.com/en-us/dotnet/api/system.array.indexof
[if-statement]: https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/if-else
[array-length]: https://docs.microsoft.com/en-us/dotnet/api/system.array.length
[for-statement]: https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/for
