# Introducción

## Sobrecarga de métodos

La _sobrecarga de métodos_ permite que varios métodos de una misma clase tengan el mismo nombre. Los métodos sobrecargados deben diferenciarse por alguno de estos aspectos:

- La cantidad de parámetros.
- El tipo de los parámetros.

No existe sobrecarga de métodos basada en el tipo de retorno.

El compilador inferirá automáticamente cuál método sobrecargado debe llamar según el número y tipo de los parámetros.

## Argumentos nombrados

Hasta ahora hemos visto que los argumentos que se pasan a un método se emparejan con los parámetros declarados según su posición. Un enfoque alternativo, sobre todo cuando una rutina recibe muchos argumentos, es emparejarlos indicando el identificador del parámetro declarado.

La siguiente sintaxis lo ilustra:

```csharp
class Card
{
    static string NewYear(int year, int month, int day)
    {
        return $"Happy {year}-{month}-{day}!";
    }
}

Card.NewYear(month: 1, day: 1, year: 2020);  // => "Happy 2020-1-1!"
```

## Parámetros opcionales

Un parámetro de método puede hacerse opcional asignándole un valor predeterminado. Al llamar un método con parámetros opcionales, no es obligatorio pasar un valor para ellos. Si no se pasa uno, se usará el valor predeterminado.

Los parámetros opcionales deben ir al final de la lista de parámetros; no pueden ir seguidos de parámetros obligatorios.

```csharp
class Card
{
    static string NewYear(int year = 2020)
    {
        return $"Happy {year}!";
    }
}

Card.NewYear();     // => "Happy 2020!"
Card.NewYear(1999); // => "Happy 1999!"
```
