# Instrucciones

La novia de Lucian ya viene de camino a casa y él todavía no ha cocinado la cena de aniversario.

En este ejercicio vas a escribir código para ayudar a Lucian a preparar una exquisita lasaña de su libro de cocina favorito.

Tienes cuatro tareas, todas relacionadas con el tiempo que se invierte en cocinar la lasaña.

## 1. Define el tiempo esperado en horno en minutos

Define el método `Lasagna.ExpectedMinutesInOven()` que no recibe parámetros y regresa cuántos minutos debe estar la lasaña en el horno. Según el libro de cocina, el tiempo esperado es de 40 minutos:

```csharp
var lasagna = new Lasagna();
lasagna.ExpectedMinutesInOven();
// => 40
```

## 2. Calcula el tiempo restante en horno en minutos

Define el método `Lasagna.RemainingMinutesInOven()` que recibe como parámetro los minutos que la lasaña ya lleva en el horno y regresa cuántos minutos más debe permanecer allí, con base en el tiempo esperado de la tarea anterior.

```csharp
var lasagna = new Lasagna();
lasagna.RemainingMinutesInOven(30);
// => 10
```

## 3. Calcula el tiempo de preparación en minutos

Define el método `Lasagna.PreparationTimeInMinutes()` que recibe como parámetro el número de capas que agregaste a la lasaña y regresa cuántos minutos invertiste en prepararla, asumiendo que cada capa te toma 2 minutos.

```csharp
var lasagna = new Lasagna();
lasagna.PreparationTimeInMinutes(2);
// => 4
```

## 4. Calcula el tiempo transcurrido en minutos

Define el método `Lasagna.ElapsedTimeInMinutes()` que recibe dos parámetros: el primero es el número de capas que agregaste a la lasaña y el segundo es el número de minutos que la lasaña ha estado en el horno. La función debe regresar cuántos minutos has trabajado en cocinarla, es decir, la suma del tiempo de preparación y el tiempo que ha pasado en el horno hasta ese momento.

```csharp
var lasagna = new Lasagna();
lasagna.ElapsedTimeInMinutes(3, 20);
// => 26
```
