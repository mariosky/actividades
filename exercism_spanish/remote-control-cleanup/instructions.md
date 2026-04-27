# Instrucciones

Otras personas desarrolladoras han estado trabajando en el proyecto del auto a control remoto. Te llamaron para limpiar el código.

## 1. Separa responsabilidades entre el auto y el sistema de telemetría

Refactoriza la clase `RemoteControlCar` para separar los métodos y propiedades de telemetría, de modo que se acceda a ellos a través de una propiedad `Telemetry`.

```csharp
var car = new RemoteControlCar();
car.Telemetry.Calibrate();
car.Telemetry.SelfTest();
car.Telemetry.ShowSponsor("Walker Industries Inc.");
car.CurrentSponsor
// => "Walker Industries Inc."
car.Telemetry.SetSpeed(100, "cps");
car.GetSpeed()
// => "100 centimeters per second"
```

## 2. Evita que otro código dependa demasiado del tipo `Telemetry`

Asegúrate de que la instancia de `Telemetry` no pueda crearse fuera del alcance del auto.

## 3. Evita que otro código dependa del struct `Speed`

Asegúrate de que el struct `Speed` no pueda usarse fuera del alcance de la clase `RemoteControlCar`.

## 4. Evita que otro código dependa del enum `SpeedUnits`

Asegúrate de que el enum `SpeedUnits` no pueda usarse fuera del alcance de la clase `RemoteControlCar`.
