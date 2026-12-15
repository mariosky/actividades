public class Vehiculo
{
    public string Marca { get; }
    public string Modelo { get; }
    public int Anio { get; }

    public Vehiculo(string marca, string modelo, int anio)
    {
        if (string.IsNullOrWhiteSpace(marca))
        {
            throw new ArgumentException("La marca es obligatoria.", nameof(marca));
        }

        if (string.IsNullOrWhiteSpace(modelo))
        {
            throw new ArgumentException("El modelo es obligatorio.", nameof(modelo));
        }

        if (anio < 1886)
        {
            throw new ArgumentOutOfRangeException(nameof(anio), "El año no puede ser anterior a 1886.");
        }

        Marca = marca.Trim();
        Modelo = modelo.Trim();
        Anio = anio;
    }

    public virtual string Descripcion() => $"{Marca} {Modelo} ({Anio})";
}

public class AutoElectrico : Vehiculo
{
    public int AutonomiaKm { get; }

    public AutoElectrico(string marca, string modelo, int anio, int autonomiaKm)
        : base(marca, modelo, anio)
    {
        if (autonomiaKm <= 0)
        {
            throw new ArgumentOutOfRangeException(nameof(autonomiaKm), "La autonomía debe ser mayor a cero.");
        }

        AutonomiaKm = autonomiaKm;
    }

    public AutoElectrico(string marca, string modelo, int anio)
        : this(marca, modelo, anio, 400)
    {
    }

    public override string Descripcion() => $"{base.Descripcion()} - {AutonomiaKm} km";
}
