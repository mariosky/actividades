# Instrucciones

En este ejercicio vas a escribir código para analizar la producción de una línea de ensamblaje en una fábrica de autos.
La velocidad de la línea puede ir de `0` (apagada) a `10` (máxima).

A su velocidad más baja (`1`), se producen `221` autos por hora.
La producción aumenta linealmente con la velocidad.
Por ejemplo, con la velocidad en `4`, debería producir `4 * 221 = 884` autos por hora.
Sin embargo, a mayor velocidad aumenta la probabilidad de producir autos defectuosos, que después deben descartarse.

You have three tasks.

## 1. Calcula la tasa de éxito

Implementa el método (_static_) `AssemblyLine.SuccessRate()` para calcular la proporción de autos que se producen sin errores para una velocidad dada.
La siguiente tabla muestra cómo influye la velocidad en la tasa de éxito:

- `0`: 0% success rate.
- `1` to `4`: 100% success rate.
- `5` to `8`: 90% success rate.
- `9`: 80% success rate.
- `10`: 77% success rate.

```csharp
AssemblyLine.SuccessRate(10)
// => 0.77
```

## 2. Calcula la tasa de producción por hora

Implementa el método (_static_) `AssemblyLine.ProductionRatePerHour()` para calcular la tasa de producción por hora, tomando en cuenta la tasa de éxito:

```csharp
AssemblyLine.ProductionRatePerHour(6)
// => 1193.4
```

Nota que el valor regresado es un `double`.

## 3. Calcula la cantidad de autos funcionales producidos por minuto

Implementa el método (_static_) `AssemblyLine.WorkingItemsPerMinute()` para calcular cuántos autos funcionales se producen por minuto:

```csharp
AssemblyLine.WorkingItemsPerMinute(6)
// => 19
```

Nota que el valor regresado es un `int`.
