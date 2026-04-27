# Pistas

## General

La documentación relacionada con `IDisposable` está [aquí][idisposable].

## 2. Escribe datos en la base de datos

Un bloque [`try`/`catch`][try-catch-finally] es necesario para asegurar que la base de datos regrese a estado `Closed` si se lanza una excepción por datos inválidos.

## 3. Confirma datos previamente escritos en la base

Un bloque [`try`/`catch`][try-catch-finally] es necesario para asegurar que la base de datos regrese a estado `Closed` si se lanza una excepción.

[idisposable]: https://docs.microsoft.com/en-us/dotnet/api/system.idisposable
[try-catch-finally]: https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/try-catch-finally
