# Instrucciones

En este ejercicio harás más trabajo con autos de control remoto.

Se desarrolló un auto experimental y la pista de pruebas debe adaptarse para manejar tanto modelos de producción como experimentales. Los dos tipos de auto ya están construidos y necesitas encontrar una forma de trabajar con ambos en la pista.

Además, los autos de producción están empezando a tener éxito. La persona a cargo del equipo quiere mantener el espíritu competitivo publicando una clasificación de los autos de producción.

## 1. Permite que los autos circulen en la misma pista de pruebas

Agrega un método a la interfaz `IRemoteControlCar` para exponer las implementaciones de `Drive()` de los dos tipos de auto.

```csharp
TestTrack.Race(new ProductionRemoteControlCar());
TestTrack.Race(new ExperimentalRemoteControlCar());
// esto debe ejecutarse sin lanzar una excepción
```

## 2. Permite comparar la distancia recorrida por distintos modelos en la pista

Agrega una propiedad a la interfaz `IRemoteControlCar` para exponer las implementaciones de la propiedad `DistanceTravelled` de los dos tipos de auto.

```csharp
var prod = new ProductionRemoteControlCar();
TestTrack.Race(prod);
var exp = new ExperimentalRemoteControlCar();
TestTrack.Race(exp);
prod.DistanceTravelled
// => 10
exp.DistanceTravelled
// => 20
```

## 3. Permite clasificar los autos de producción

Implementa la interfaz `IComparable<T>` en la clase `ProductionRemoteControlCar`. El orden predeterminado para ordenar los autos debe ser ascendente según su número de victorias.

Implementa el método estático `TestTrack.GetRankedCars()` para devolver los autos recibidos ordenados de forma ascendente por número de victorias.

```csharp
var prc1 = new ProductionRemoteControlCar();
var prc2 = new ProductionRemoteControlCar();
prc1.NumberOfVictories = 3;
prc2.NumberOfVictories = 2;
var rankings = TestTrack.GetRankedCars(prc1, prc2);
// => rankings[1] == prc1
```
