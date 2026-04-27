static class GameMaster
{
    public static string Describe(Character character)
    {
        throw new NotImplementedException("Por favor implementa el método estático GameMaster.Describe(Character)");
    }

    public static string Describe(Destination destination)
    {
        throw new NotImplementedException("Por favor implementa el método estático GameMaster.Describe(Destination)");
    }

    public static string Describe(TravelMethod travelMethod)
    {
        throw new NotImplementedException("Por favor implementa el método estático GameMaster.Describe(TravelMethod)");
    }

    public static string Describe(Character character, Destination destination, TravelMethod travelMethod)
    {
        throw new NotImplementedException("Por favor implementa el método estático GameMaster.Describe(Character, Destination, TravelMethod)");
    }

    public static string Describe(Character character, Destination destination)
    {
        throw new NotImplementedException("Por favor implementa el método estático GameMaster.Describe(Character, Destination)");
    }
}

class Character
{
    public string Class { get; set; }
    public int Level { get; set; }
    public int HitPoints { get; set; }
}

class Destination
{
    public string Name { get; set; }
    public int Inhabitants { get; set; }
}

enum TravelMethod
{
    Walking,
    Horseback
}
