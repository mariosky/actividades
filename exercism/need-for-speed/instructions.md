# Instrucciones

En este ejercicio vas a organizar carreras entre distintos tipos de autos a control remoto. Cada auto tiene sus propias características de velocidad y consumo de batería.

Los autos comienzan con la batería llena al 100%. Cada vez que conduces un auto con el control remoto, avanza la cantidad de metros indicada por su velocidad y disminuye el porcentaje restante de batería según su consumo.

Si la batería de un auto está por debajo de su porcentaje de consumo, ya no podrás conducirlo.

Cada pista de carreras tiene su propia distancia. Los autos se evalúan verificando si pueden terminar la pista sin quedarse sin batería.

Tienes seis tareas, todas relacionadas con instancias de autos a control remoto.

## 1. Crea un auto a control remoto

Permite crear un auto a control remoto definiendo un constructor para la clase `RemoteControlCar` que reciba la velocidad del auto en metros y el porcentaje de consumo de batería, ambos de tipo `int`:

```csharp
int speed = 5;
int batteryDrain = 2;
var car = new RemoteControlCar(speed, batteryDrain);
```

## 2. Crea una pista de carreras

Permite crear una pista de carreras definiendo un constructor para la clase `RaceTrack` que reciba como único parámetro la distancia de la pista en metros, de tipo `int`:

```csharp
int distance = 800;
var raceTrack = new RaceTrack(distance);
```

## 3. Conduce el auto

Implementa el método `RemoteControlCar.Drive()` que actualiza la cantidad de metros recorridos con base en la velocidad del auto. También implementa `RemoteControlCar.DistanceDriven()` para regresar cuántos metros ha recorrido:

```csharp
int speed = 5;
int batteryDrain = 2;
var car = new RemoteControlCar(speed, batteryDrain);
car.Drive();

car.DistanceDriven();
// => 5
```

## 4. Revisa si la batería está agotada

Actualiza el método `RemoteControlCar.Drive()` para que consuma batería según el porcentaje de consumo del auto. También implementa `RemoteControlCar.BatteryDrained()` para indicar si la batería está agotada:

```csharp
int speed = 5;
int batteryDrain = 2;
var car = new RemoteControlCar(speed, batteryDrain);
car.Drive();

car.BatteryDrained();
// => false
```

## 5. Crea el auto a control remoto Nitro

El auto a control remoto más vendido es el Nitro, que tiene una impresionante velocidad de 50 metros y un consumo de batería del 4%. Implementa el método (static) `RemoteControlCar.Nitro()` para regresar este tipo de auto:

```csharp
var car = RemoteControlCar.Nitro();
car.Drive();
car.DistanceDriven();
// => 50
```
## 6. Revisa si un auto a control remoto puede terminar una carrera

Para terminar una pista, un auto debe poder recorrer la distancia total sin agotar su batería antes de cruzar la meta. Implementa el método `RaceTrack.TryFinishTrack()` que recibe una instancia de `RemoteControlCar` y regresa `true` si el auto puede terminar la pista; en caso contrario, debe regresar `false`:

```csharp
int speed = 5;
int batteryDrain = 2;
var car = new RemoteControlCar(speed, batteryDrain);

int distance = 100;
var raceTrack = new RaceTrack(distance);

raceTrack.TryFinishTrack(car);
// => true
```
