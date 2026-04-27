# Instrucciones

Te encanta observar aves y llevas un registro de cuántas han visitado tu jardín durante los últimos siete días.

Tienes seis tareas, todas relacionadas con la cantidad de aves que han visitado tu jardín.

## 1. Revisa cuántas aves hubo la semana pasada

Para fines de comparación, siempre tienes a la mano una copia de los conteos de la semana pasada, que fueron: 0, 2, 5, 3, 7, 8 y 4. Implementa el método (_static_) `BirdCount.LastWeek()` que regresa esos conteos:

```csharp
BirdCount.LastWeek();
// => [0, 2, 5, 3, 7, 8, 4]
```

## 2. Revisa cuántas aves visitaron hoy

Implementa el método `BirdCount.Today()` para regresar cuántas aves visitaron tu jardín hoy. Los conteos están ordenados por día: el primer elemento corresponde al día más antiguo y el último elemento corresponde a hoy.

```csharp
int[] birdsPerDay = { 2, 5, 0, 7, 4, 1 };
var birdCount = new BirdCount(birdsPerDay);
birdCount.Today();
// => 1
```

## 3. Incrementa el conteo de hoy

Implementa el método `BirdCount.IncrementTodaysCount()` para incrementar el conteo de hoy:

```csharp
int[] birdsPerDay = { 2, 5, 0, 7, 4, 1 };
var birdCount = new BirdCount(birdsPerDay);
birdCount.IncrementTodaysCount();
birdCount.Today();
// => 2
```

## 4. Revisa si hubo un día sin aves visitantes

Implementa el método `BirdCount.HasDayWithoutBirds()` que regresa `true` si hubo un día en que ninguna ave visitó el jardín; en caso contrario, debe regresar `false`:

```csharp
int[] birdsPerDay = { 2, 5, 0, 7, 4, 1 };
var birdCount = new BirdCount(birdsPerDay);
birdCount.HasDayWithoutBirds();
// => true
```

## 5. Calcula cuántas aves visitaron el jardín durante los primeros días

Implementa el método `BirdCount.CountForFirstDays()` que regresa el número de aves que han visitado tu jardín desde el inicio de la semana, limitado al número de días indicado desde ese mismo inicio.

```csharp
int[] birdsPerDay = { 2, 5, 0, 7, 4, 1 };
var birdCount = new BirdCount(birdsPerDay);
birdCount.CountForFirstDays(4);
// => 14
```

## 6. Calcula el número de días ocupados

Hay días más ocupados que otros. Un día ocupado es aquel en el que cinco o más aves visitaron tu jardín.
Implementa el método `BirdCount.BusyDays()` para regresar el número de días ocupados:

```csharp
int[] birdsPerDay = { 2, 5, 0, 7, 4, 1 };
var birdCount = new BirdCount(birdsPerDay);
birdCount.BusyDays();
// => 2
```
