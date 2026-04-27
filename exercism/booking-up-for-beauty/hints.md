# Pistas

## General

- [Tutorial sobre fechas y horas de csharp.net][csharp.net-datetimes-working-with-datetimes-time]

## 1. Convierte en `DateTime` la fecha de una cita

- La clase `DateTime` tiene varios métodos para [convertir][docs.microsoft.com_parsing-date] un `string` en un `DateTime`.

## 2. Revisa si una cita ya pasó

- Los objetos `DateTime` pueden compararse usando los [operadores de comparación][docs.microsoft.com_datetime-operators] predeterminados.
- Existe una [propiedad][docs.microsoft.com_datetime-properties] para obtener la fecha y hora actuales.

## 3. Revisa si una cita es por la tarde

- Puedes acceder a la parte de la hora de un objeto `DateTime` mediante una de sus [propiedades][docs.microsoft.com_datetime-properties].

## 4. Describe la fecha y hora de la cita

- Las pruebas se ejecutan como si corrieran en una máquina de Estados Unidos, así que al convertir un `DateTime` a `string` obtendrás fechas y horas en formato estadounidense.
- Al convertir un `DateTime` a `string`, puedes usar una [cadena de formato estándar][docs.microsoft.com_standard-date-and-time-format-strings] o una [cadena de formato personalizada][docs.microsoft.com_custom-date-and-time-format-strings].

## 5. Regresa la fecha del aniversario

- Usa uno de los [constructores][constructors] de `DateTime` para crear una nueva instancia.
- Puedes usar una de las [propiedades][docs.microsoft.com_datetime-properties] de la fecha y hora actuales para obtener el año actual.

[docs.microsoft.com_parsing-date]: https://docs.microsoft.com/en-us/dotnet/standard/base-types/parsing-datetime
[docs.microsoft.com_datetime-operators]: https://docs.microsoft.com/en-us/dotnet/api/system.datetime
[docs.microsoft.com_datetime-properties]: https://docs.microsoft.com/en-us/dotnet/api/system.datetime
[docs.microsoft.com_standard-date-and-time-format-strings]: https://docs.microsoft.com/en-us/dotnet/standard/base-types/standard-date-and-time-format-strings
[docs.microsoft.com_custom-date-and-time-format-strings]: https://docs.microsoft.com/en-us/dotnet/standard/base-types/custom-date-and-time-format-strings
[csharp.net-datetimes-working-with-datetimes-time]: https://csharp.net-tutorials.com/data-types/working-with-dates-time//
[constructors]: https://docs.microsoft.com/en-us/dotnet/api/system.datetime
