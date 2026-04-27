# Instrucciones

En este ejercicio vas a trabajar en un sistema de citas para un salón de belleza en Nueva York que abrió el 15 de septiembre de 2012.

Tienes cinco tareas, todas relacionadas con fechas de citas. Las fechas y horas usarán uno de los siguientes tres formatos:

- `"7/25/2019 13:45:00"`
- `"July 25, 2019 13:45:00"`
- `"Thursday, July 25, 2019 13:45:00"`

Las pruebas configurarán automáticamente la cultura `en-US`; no necesitas establecerla ni especificarla tú.

## 1. Convierte en `DateTime` la fecha de una cita

Implementa el método (_static_) `Appointment.Schedule()` para convertir la representación textual de una fecha de cita en el `DateTime` correspondiente:

```csharp
Appointment.Schedule("7/25/2019 13:45:00")
// => new DateTime(2019, 7, 25, 13, 45, 0)
```

## 2. Revisa si una cita ya pasó

Implementa el método (_static_) `Appointment.HasPassed()` que recibe la fecha de una cita y revisa si la cita ya ocurrió:

```csharp
Appointment.HasPassed(new DateTime(1999, 12, 31, 9, 0, 0))
// => true
```

## 3. Revisa si una cita es por la tarde

Implementa el método (_static_) `Appointment.IsAfternoonAppointment()` que recibe la fecha de una cita y revisa si la cita es por la tarde, es decir, si ocurre a partir de las 12:00 y antes de las 18:00:

```csharp
Appointment.IsAfternoonAppointment(new DateTime(2019, 03, 29, 15, 0, 0))
// => true
```

## 4. Describe la fecha y hora de la cita

Implementa el método (_static_) `Appointment.Description()` que recibe la fecha de una cita y regresa una descripción de esa fecha y hora:

```csharp
Appointment.Description(new DateTime(2019, 03, 29, 15, 0, 0))
// => "You have an appointment on 3/29/2019 3:00:00 PM."
```

## 5. Regresa la fecha del aniversario

Implementa el método (_static_) `Appointment.AnniversaryDate()` que regresa la fecha del aniversario de este año, que es el 15 de septiembre:

```csharp
Appointment.AnniversaryDate()
// => new DateTime(2019, 9, 15, 0, 0, 0)
```
