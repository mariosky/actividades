public class RemoteControlCar
{
    private int batteryPercentage = 100;
    private int distanceDrivenInMeters = 0;
    private string[] sponsors = new string[0];
    private int latestSerialNum = 0;

    public void Drive()
    {
        if (batteryPercentage > 0)
        {
            batteryPercentage -= 10;
            distanceDrivenInMeters += 2;
        }
    }

    public void SetSponsors(params string[] sponsors)
    {
        throw new NotImplementedException("Implementa el método RemoteControlCar.SetSponsors().");
    }

    public string DisplaySponsor(int sponsorNum)
    {
        throw new NotImplementedException("Implementa el método RemoteControlCar.DisplaySponsor().");
    }

    public bool GetTelemetryData(ref int serialNum,
        out int batteryPercentage, out int distanceDrivenInMeters)
    {
        throw new NotImplementedException("Implementa el método RemoteControlCar.GetTelemetryData().");
    }

    public static RemoteControlCar Buy()
    {
        return new RemoteControlCar();
    }
}

public class TelemetryClient
{
    private RemoteControlCar car;

    public TelemetryClient(RemoteControlCar car)
    {
        this.car = car;
    }

    public string GetBatteryUsagePerMeter(int serialNum)
    {
        throw new NotImplementedException("Implementa el método TelemetryClient.GetBatteryUsagePerMeter().");
    }
}
