# Instrucciones

En este ejercicio vuelves al mundo de los salones de belleza, que apareció por primera vez en el ejercicio `datetimes`. Como ya ha pasado con varios de tus proyectos, otra de tus clientas tuvo mucho éxito y abrió sucursales en Londres y París, además de su sede en Nueva York.

## 1. Muestra la hora local equivalente de citas registradas en UTC

Implementa el método estático `Appointment.ShowLocalTime()` que recibe una hora en UTC y la regresa como hora local.

```csharp
// For a student in NY
Appointment.ShowLocalTime(new DateTime(2030, 7, 25, 13, 45, 0));
// => {2030, 7, 25, 8, 45, 0}
```

## 2. Agenda citas en Nueva York, Londres y París

Cada salón es responsable de registrar sus propias citas. La hora capturada debe interpretarse como local para la sucursal correspondiente. Por ejemplo, si alguien captura `13:45` para la sucursal de Nueva York, espera que la clienta llegue poco después de la comida. Del mismo modo, si alguien captura `13:45` para la sucursal de Londres, también espera que la clienta llegue poco después de la comida.

Te servirá conocer los identificadores de zona horaria para Nueva York, Londres y París.

En Mac (OSX) y Linux son:

- New York - America/New_York
- London - Europe/London
- Paris - Europe/Paris

En Windows son:

- New York - Eastern Standard Time
- London - GMT Standard Time
- Paris - W. Europe Standard Time

Implementa la sobrecarga estática `Appointment.Schedule()` que recibe una ubicación y una cadena con fecha y hora, y regresa la cita en UTC.

La implementación de `Schedule()` debe permitir que el código funcione en Linux, Windows y Mac una vez compilado. Este es el primer ejercicio donde necesitas tomar en cuenta el sistema operativo. Será necesario manejar rutas de código distintas para adaptarse a las diferencias entre identificadores de zonas horarias descritas arriba.

Se garantiza que las cadenas de fecha y hora de entrada serán válidas.

```csharp
Appointment.Schedule("7/25/2030 13:45:00", Location.Paris);
// => {2030, 7, 25, 11, 45, 0}
```

## 3. Genera alertas para clientas antes de la cita

Implementa el método estático `Appointment.GetAlertTime()` para generar alertas 1 día antes (`Early`), 1 hora con 45 minutos antes (`Standard`) y 30 minutos antes (`Late`) de la cita.

```csharp
Appointment.GetAlertTime(new DateTime(2030, 7, 25, 14, 45, 0), AlertLevel.Early);
// => {2030, 7, 24, 14, 45, 0}
```

## 4. Detecta si el horario de verano cambió recientemente

Implementa el método estático `Appointment.HasDaylightSavingChanged()` para regresar `true` si el horario de verano se activó o desactivó en los últimos 7 días.

```csharp
Appointment.HasDaylightSavingChanged(new DateTime(2020, 3, 30, 14, 45, 0), Location.London);
// => true
```

## 5. Usa el formato local de fecha y hora para capturar citas

Para que el personal local pueda capturar citas en un formato familiar, te pidieron crear una rutina experimental que permita ingresar fechas y horas usando el formato predeterminado de la sucursal.

Implementa el método `Appointment.NormalizeDateTime()` que recibe una cadena bien formada con fecha y hora en un formato apropiado para la ubicación y la convierte en un objeto `DateTime`. No debe intentarse convertir esa fecha y hora a UTC.

Si se captura un formato inválido, debe regresarse un `DateTime` con valor `1/1/1`.

```csharp
Appointment.NormalizeDateTime("25/11/2019 13:45:00", Location.London);
// => {2019, 11, 25, 13, 45, 0}
Appointment.NormalizeDateTime("25/11/2019 13:45:00", Location.NewYork);
// => {1, 1, 1, 0, 0, 0}
```
