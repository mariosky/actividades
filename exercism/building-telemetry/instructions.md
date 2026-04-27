# Instrucciones

El proyecto del auto a control remoto que iniciaste en el ejercicio `classes` ha ido bien y, gracias a varios patrocinios recientes, ahora hay presupuesto para mejoras.

Parte de ese presupuesto se usará para agregar telemetría.

Para mantener contentos a los patrocinadores, se instaló un panel en el auto que muestra sus nombres mientras da vueltas en la pista.

Como podrás imaginar, toda esta tecnología nueva ha reducido de forma importante la duración de la batería.

## 1. Haz que el auto muestre nombres de patrocinadores

Implementa `SetSponsors()` para recibir uno o más nombres de patrocinadores y guardarlos en el auto.

El argumento de `SetSponsors()` siempre será distinto de `null`.

Implementa `DisplaySponsor()` para mostrar el patrocinador seleccionado. El primer patrocinador recibido tiene `sponsorNum` igual a 0, el segundo 1, y así sucesivamente.

```csharp
var car = RemoteControlCar.Buy();
car.SetSponsors("Exercism", "Walker Industries", "Acme Co.");
var sp2 = car.DisplaySponsor(sponsorNum: 1);
// => "Walker Industries"
```

## 2. Obtén los datos de telemetría del auto

Implementa el método `RemoteControlCar.GetTelemetryData()`.

`GetTelemetryData()` debe exponer el porcentaje de batería y la distancia recorrida en metros mediante parámetros `out`.

`GetTelemetryData()` debe regresar `false` si el argumento `serialNum` es menor que el valor recibido anteriormente. Esto simula un problema con varios nodos de telemetría. En ese caso, `serialNum` debe actualizarse al mayor valor previo recibido, y tanto el porcentaje de batería como los metros recorridos deben establecerse en `-1`. Si la llamada tiene éxito, `serialNum` debe permanecer sin cambios.

```csharp
var car = RemoteControlCar.Buy();
car.Drive();
car.Drive();
int serialNum = 4;
car.GetTelemetryData(ref serialNum, out int batteryPercentage, out int distanceDrivenInMeters);
// => true, 4L, 80, 4

serialNum = 1;
car.GetTelemetryData(ref serialNum, out batteryPercentage, out distanceDrivenInMeters);
// => false, 4L, -1, -1
```

## 3. Calcula el uso de batería por metro en el sistema de telemetría

Implementa el método `TelemetryClient.GetBatteryUsagePerMeter()`.

Este método debe llamar a `RemoteControlCar.GetTelemetryData()`. Si `GetTelemetryData()` regresa `false`, o si el auto no se ha conducido todavía, entonces esta rutina debe regresar `"no data"`. Si `GetTelemetryData()` regresa `true`, entonces debe regresar un mensaje con la forma `"usage-per-meter=BATTERY-USAGE-PER-METER"`, donde el cálculo es `(100 - current battery percentage)` dividido entre la distancia recorrida hasta ese momento en metros.

```csharp
var car = RemoteControlCar.Buy();
car.Drive();
car.Drive();
var tc = new TelemetryClient(car);
int serialNum = 4;
tc.GetBatteryUsagePerMeter(serialNum);
// => "usage-per-meter=5"

serialNum = 1;
tc.GetBatteryUsagePerMeter(serialNum);
// => "no data"
```
