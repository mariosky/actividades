# Pistas

## General

- [String interpolation][string-interpolation]: tutorial sobre cómo usar interpolación de cadenas.
- [Formatting types][formatting-types]: tipos de formato disponibles.
- [Standard numeric format strings][standard-numeric-format-strings]: lista de formatos numéricos estándar.
- [Custom numeric format strings][custom-numeric-format-strings]: cómo definir formatos numéricos personalizados.
- [Standard date and time format strings][standard-date-and-time-format-strings]: lista de formatos estándar de fecha y hora.
- [Custom date and time format strings][custom-date-and-time-format-strings]: cómo definir formatos personalizados de fecha y hora.
- [`String.Format()`][string-format]: API de biblioteca.

## 1. Muestra los nombres de la pareja separados por un corazón

- Revisa la explicación sobre [interpolación de cadenas][string-interpolation].

## 2. Muestra las iniciales de la pareja dentro de un corazón en ASCII art

- Este [artículo][verbatim-strings] explica los literales de cadena verbatim.
- Este [documento][string-format] explica `String.Format()`.

## 3. Muestra formatos sensibles a la configuración regional para estudiantes de intercambio alemanes

- Para trabajar con cadenas interpoladas, revisa la documentación de [`FormattableString`][formattable-string]. Puede ser más sencillo empezar con [formateo compuesto][composite-formatting].
- Necesitarás trabajar con [`CultureInfo`][culture-info]. Nota que implementa la interfaz [`IFormatProvider`][format-provider].

[string-interpolation]: https://docs.microsoft.com/en-us/dotnet/csharp/tutorials/string-interpolation
[format-provider]: https://docs.microsoft.com/en-us/dotnet/api/system.iformatprovider
[custom-formatter]: https://docs.microsoft.com/en-us/dotnet/api/system.icustomformatter
[string-format]: https://docs.microsoft.com/en-us/dotnet/api/system.string.format
[verbatim-strings]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/strings/#regular-and-verbatim-string-literals
[culture-info]: https://docs.microsoft.com/en-us/dotnet/api/system.globalization.cultureinfo
[formattable-string]: https://docs.microsoft.com/en-us/dotnet/api/system.formattablestring
[formatting-types]: https://docs.microsoft.com/en-us/dotnet/standard/base-types/formatting-types
[standard-numeric-format-strings]: https://docs.microsoft.com/en-us/dotnet/standard/base-types/standard-numeric-format-strings
[custom-numeric-format-strings]: https://docs.microsoft.com/en-us/dotnet/standard/base-types/custom-numeric-format-strings
[standard-date-and-time-format-strings]: https://docs.microsoft.com/en-us/dotnet/standard/base-types/standard-date-and-time-format-strings
[custom-date-and-time-format-strings]: https://docs.microsoft.com/en-us/dotnet/standard/base-types/custom-date-and-time-format-strings
[composite-formatting]: https://docs.microsoft.com/en-us/dotnet/standard/base-types/composite-formatting
