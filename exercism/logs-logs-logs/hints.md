# Pistas

## General

- [Tutorial sobre cómo trabajar con enums][docs.microsoft.com-enumeration-types].

## 1. Interpreta el nivel de log

- Existe un [método para obtener una parte de una cadena][docs.microsoft.com_system_string_substring].
- Puedes usar una instrucción [`switch`][docs.microsoft.com_keyword_switch] para manejar elegantemente los distintos niveles de log.

## 2. Maneja niveles de log desconocidos

- Existe un [caso especial de switch][docs.microsoft.com_keyword_switch_default] que sirve para capturar casos no especificados.

## 3. Convierte una línea de log a formato corto

- Se pueden [asignar valores específicos a los miembros de un enum][docs.microsoft.com_creating-an-enumeration-type].
- Convertir un enum a número puede hacerse mediante [casting][docs.microsoft.com_enumeration-types-casting] o usando una [format string][docs.microsoft.com_system.enum.tostring].

[docs.microsoft.com-enumeration-types]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/enumeration-types
[docs.microsoft.com_system_string_substring]: https://docs.microsoft.com/en-us/dotnet/api/system.string.substring
[docs.microsoft.com_keyword_switch]: https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/switch
[docs.microsoft.com_keyword_switch_default]: https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/switch#the-default-case
[docs.microsoft.com_enumeration-types-casting]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/enumeration-types#code-try-1
[docs.microsoft.com_creating-an-enumeration-type]: https://docs.microsoft.com/en-us/dotnet/api/system.enum
[docs.microsoft.com_system.enum.tostring]: https://docs.microsoft.com/en-us/dotnet/api/system.enum.tostring
