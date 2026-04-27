# Introducción

## Tiempo

En .NET, el concepto de _tiempo_ se maneja con el struct `DateTime`. Existen rutinas para convertir entre hora local y UTC. También puedes hacer operaciones aritméticas con ayuda de `TimeSpan`.

## Zona horaria

La clase `TimeZoneInfo` ofrece rutinas para manejar diferencias entre zonas horarias. También contiene métodos que facilitan trabajar con el horario de verano.

La clase `CultureInfo` permite trabajar con formatos de fecha y hora dependientes de la configuración regional.

Para escribir código multiplataforma, la clase `RuntimeInformation` permite detectar si tu código se está ejecutando en Linux, Windows u OSX.
