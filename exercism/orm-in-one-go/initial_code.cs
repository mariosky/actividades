public class Orm
{
    private Database database;

    public Orm(Database database)
    {
        this.database = database;
    }

    public void Write(string data)
    {
        throw new NotImplementedException($"Implementa el método Orm.Write().");
    }

    public bool WriteSafely(string data)
    {
        throw new NotImplementedException($"Implementa el método Orm.WriteSafely().");
    }
}
