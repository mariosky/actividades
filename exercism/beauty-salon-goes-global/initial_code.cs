public enum Location
{
    NewYork,
    London,
    Paris
}

public enum AlertLevel
{
    Early,
    Standard,
    Late
}

public static class Appointment
{
    public static DateTime ShowLocalTime(DateTime dtUtc)
    {
        throw new NotImplementedException("Implementa el método (static) Appointment.ShowLocalTime().");
    }

    public static DateTime Schedule(string appointmentDateDescription, Location location)
    {
        throw new NotImplementedException("Implementa el método (static) Appointment.Schedule().");
    }

    public static DateTime GetAlertTime(DateTime appointment, AlertLevel alertLevel)
    {
        throw new NotImplementedException("Implementa el método (static) Appointment.GetAlertTime().");
    }

    public static bool HasDaylightSavingChanged(DateTime dt, Location location)
    {
        throw new NotImplementedException("Implementa el método (static) Appointment.HasDaylightSavingChanged().");
    }

    public static DateTime NormalizeDateTime(string dtStr, Location location)
    {
        throw new NotImplementedException("Implementa el método (static) Appointment.NormalizeDateTime().");
    }
}
