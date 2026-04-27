# Pistas

## General

- Esta documentación sobre [nested types][nested-types] detalla la sintaxis.

## 1. Separa responsabilidades entre el auto y el sistema de telemetría

- Los miembros de `RemoteControlCar` con sufijo `"_Telemetry"` podrían moverse a una clase separada.

## 2. Evita que otro código dependa demasiado del tipo `Telemetry`

- Las [interfaces][interfaces] son la clave aquí.

## 3. Evita que otro código dependa del struct `Speed`

- Vale la pena pensar un poco en los [niveles de acceso][access-levels].

[nested-types]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/nested-types
[interfaces]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/interfaces/
[access-levels]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/access-modifiers
