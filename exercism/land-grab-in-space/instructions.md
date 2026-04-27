# Instrucciones

El departamento de reclamaciones de Isaacs Asteroid Exploration Co. te encargó mejorar el rendimiento de su sistema de reclamación de terrenos.

Cada vez que un nuevo asteroide está listo para explotarse, se invita a personas especuladoras a reclamar una parcela. El terreno del asteroide está dividido en parcelas de 4 lados. Las reclamaciones se hacen especificando sus dimensiones.

Tu objetivo es desarrollar un sistema eficiente para manejar esta fiebre de reclamaciones, que en el pasado ha hecho que el sitio web falle.

La unidad de medida es 100 metros, pero puede ignorarse en estas tareas.

## 1. Define un `Plot`

Completa la implementación del struct `Plot`, que está compuesto por 4 structs `Coord`, recibidos en su constructor.

## 2. Permite registrar reclamaciones indicando un `Plot`

Implementa el método `ClaimsHandler.StakeClaim()` para registrar una reclamación.

Implementa el método `ClaimsHandler.IsClaimStaked()` para determinar si una reclamación ya fue registrada.

```csharp
var ch = new ClaimsHandler();
ch.StakeClaim(new Plot(new Coord(1,1), new Coord(2,1), new Coord(1,2), new Coord(2,2)));
ch.IsClaimStaked(new Plot(new Coord(1,1), new Coord(2,1), new Coord(1,2), new Coord(2,2)));
// => true
```

## 3. Revisa si la reclamación actual es la misma que la anterior

Implementa el método `ClaimsHandler.IsLastClaim()` para comparar la reclamación actual con la previa.

```csharp
var ch = new ClaimsHandler();
ch.StakeClaim(new Plot(new Coord(1,1), new Coord(2,1), new Coord(1,2), new Coord(2,2)));
ch.IsLastClaim(new Plot(new Coord(1,1), new Coord(2,1), new Coord(1,2), new Coord(2,2)));
// => true
```

## 4. Encuentra el `Plot` reclamado que tenga el lado más largo

Implementa el método `ClaimsHandler.GetClaimWithLongestSide()` para examinar todas las reclamaciones registradas y regresar el `Plot` con el lado más largo. Se garantiza que los datos de coordenadas forman una figura rectangular contigua.

```csharp
var ch = new ClaimsHandler();
ch.StakeClaim(new Plot(new Coord(1,1), new Coord(2,1), new Coord(1,2), new Coord(2,2)));
ch.StakeClaim(new Plot(new Coord(10,1), new Coord(20,1), new Coord(10,2), new Coord(20,2)));
ch.GetClaimWithLongestSide();
// => new Plot(new Coord(1,1), new Coord(20,1), new Coord(1,2), new Coord(2,2))
```
