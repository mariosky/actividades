# Pistas

## General

- Este [artículo][time-overview] ofrece una vista general de fechas, horas y zonas horarias en .NET.
- La documentación del struct `DateTime` está [aquí][date-time].

## 1. Muestra la hora local equivalente de citas registradas en UTC

Busca un miembro apropiado de `DateTime` que convierta de UTC a hora local.

## 2. Agenda citas en Nueva York, Londres y París

Usa la clase [`TimeZoneInfo`][time-zone-info] y selecciona los identificadores de zona horaria apropiados a partir de las instrucciones. Recuerda que Windows y OSX/Linux usan identificadores distintos.

El método [`RuntimeInformation.IsOSPlatform()`] es clave para tener rutas de código que atiendan distintos sistemas operativos.

## 3. Genera alertas para clientas antes de la cita

Una opción es usar [`TimeSpan`][time-span] para hacer operaciones con horas.

## 4. Detecta si el horario de verano cambió recientemente

`TimeZoneInfo` tiene métodos apropiados para resolver esto.

## 5. Usa el formato local de fecha y hora para capturar citas

Revisa `DateTime.Parse()` y [`CultureInfo`][culture-info].

[time-overview]: https://docs.microsoft.com/en-us/dotnet/standard/datetime/
[date-time]: https://docs.microsoft.com/en-us/dotnet/api/system.datetime
[time-span]: https://docs.microsoft.com/en-us/dotnet/api/system.timespan
[culture-info]: https://docs.microsoft.com/en-us/dotnet/api/system.globalization.cultureinfo
[time-zone-info]: https://docs.microsoft.com/en-us/dotnet/api/system.timezoneinfo
