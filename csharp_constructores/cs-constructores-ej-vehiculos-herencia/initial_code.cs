public class Vehiculo
{
    public string Marca { get; }
    public string Modelo { get; }
    public int Anio { get; }

    public Vehiculo(string marca, string modelo, int anio)
    {
        throw new NotImplementedException("Por favor implementa el constructor Vehiculo(string, string, int)");
    }

    public virtual string Descripcion()
    {
        throw new NotImplementedException("Por favor implementa Vehiculo.Descripcion()");
    }
}

public class AutoElectrico : Vehiculo
{
    public int AutonomiaKm { get; }

    public AutoElectrico(string marca, string modelo, int anio, int autonomiaKm)
        : base(marca, modelo, anio)
    {
        throw new NotImplementedException("Por favor implementa AutoElectrico(string, string, int, int)");
    }

    public AutoElectrico(string marca, string modelo, int anio)
        : this(marca, modelo, anio, 400)
    {
    }

    public override string Descripcion()
    {
        throw new NotImplementedException("Por favor implementa AutoElectrico.Descripcion()");
    }
}
