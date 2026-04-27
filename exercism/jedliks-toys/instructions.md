# Instrucciones

En este ejercicio vas a jugar con un auto a control remoto que por fin pudiste comprar después de ahorrar lo suficiente.

Los autos comienzan con la batería llena al 100%. Cada vez que conduces el auto con el control remoto, avanza 20 metros y consume un punto porcentual de batería.

El auto a control remoto tiene una pantalla LED que muestra dos datos:

- The total distance it has driven, displayed as: `"Driven <METERS> meters"`.
- The remaining battery charge, displayed as: `"Battery at <PERCENTAGE>%"`.

Si la batería está en 0%, ya no puedes conducir el auto y la pantalla mostrará `"Battery empty"`.

Tienes seis tareas, todas relacionadas con instancias de autos a control remoto.

## 1. Compra un auto a control remoto nuevo

Implementa el método (_static_) `RemoteControlCar.Buy()` para regresar una nueva instancia de auto a control remoto:

```csharp
RemoteControlCar car = RemoteControlCar.Buy();
```

## 2. Muestra la distancia recorrida

Implementa el método `RemoteControlCar.DistanceDisplay()` para regresar la distancia tal como aparece en la pantalla LED:

```csharp
var car = RemoteControlCar.Buy();
car.DistanceDisplay();
// => "Driven 0 meters"
```

## 3. Muestra el porcentaje de batería

Implementa el método `RemoteControlCar.BatteryDisplay()` para regresar el porcentaje de batería tal como aparece en la pantalla LED:

```csharp
var car = RemoteControlCar.Buy();
car.BatteryDisplay();
// => "Battery at 100%"
```

## 4. Actualiza los metros recorridos al conducir

Implementa el método `RemoteControlCar.Drive()` que actualiza la cantidad de metros recorridos:

```csharp
var car = RemoteControlCar.Buy();
car.Drive();
car.Drive();
car.DistanceDisplay();
// => "Driven 40 meters"
```

## 5. Actualiza el porcentaje de batería al conducir

Actualiza el método `RemoteControlCar.Drive()` para que también actualice el porcentaje de batería:

```csharp
var car = RemoteControlCar.Buy();
car.Drive();
car.Drive();
car.BatteryDisplay();
// => "Battery at 98%"
```

## 6. Impide conducir cuando la batería está agotada

Actualiza el método `RemoteControlCar.Drive()` para que no aumente la distancia recorrida ni disminuya el porcentaje de batería cuando la batería esté agotada, es decir, en 0%:

```csharp
var car = RemoteControlCar.Buy();

// Agota la batería
// ...

car.DistanceDisplay();
// => "Driven 2000 meters"

car.BatteryDisplay();
// => "Battery empty"
```
