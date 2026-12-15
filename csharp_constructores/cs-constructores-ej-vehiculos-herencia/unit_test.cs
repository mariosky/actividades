public class VehiculosHerenciaTests
{
    [Fact]
    public void Crea_vehiculo_valido_y_formatea_descripcion()
    {
        var v = new Vehiculo("  Toyota ", " Corolla ", 2024);
        Assert.Equal("Toyota", v.Marca);
        Assert.Equal("Corolla", v.Modelo);
        Assert.Equal(2024, v.Anio);
        Assert.Equal("Toyota Corolla (2024)", v.Descripcion());
    }

    [Fact]
    public void Vehiculo_rechaza_marca_modelo_o_anio_invalidos()
    {
        Assert.Throws<ArgumentException>(() => new Vehiculo("", "Civic", 2020));
        Assert.Throws<ArgumentException>(() => new Vehiculo("Honda", "   ", 2020));
        Assert.Throws<ArgumentOutOfRangeException>(() => new Vehiculo("Benz", "Patent", 1800));
    }

    [Fact]
    public void AutoElectrico_inicializa_base_y_autonomia()
    {
        var ev = new AutoElectrico("Tesla", "Model 3", 2025, 513);
        Assert.Equal("Tesla", ev.Marca);
        Assert.Equal("Model 3", ev.Modelo);
        Assert.Equal(2025, ev.Anio);
        Assert.Equal(513, ev.AutonomiaKm);
        Assert.Equal("Tesla Model 3 (2025) - 513 km", ev.Descripcion());
    }

    [Fact]
    public void AutoElectrico_sobrecarga_usa_autonomia_por_defecto_400()
    {
        var ev = new AutoElectrico("BYD", "Dolphin", 2026);
        Assert.Equal(400, ev.AutonomiaKm);
        Assert.Equal("BYD Dolphin (2026) - 400 km", ev.Descripcion());
    }

    [Fact]
    public void AutoElectrico_hereda_validaciones_de_vehiculo()
    {
        Assert.Throws<ArgumentException>(() => new AutoElectrico("", "Leaf", 2024, 300));
        Assert.Throws<ArgumentOutOfRangeException>(() => new AutoElectrico("Nissan", "Leaf", 1850, 300));
    }

    [Fact]
    public void AutoElectrico_rechaza_autonomia_cero_o_negativa()
    {
        Assert.Throws<ArgumentOutOfRangeException>(() => new AutoElectrico("Nissan", "Leaf", 2024, 0));
        Assert.Throws<ArgumentOutOfRangeException>(() => new AutoElectrico("Nissan", "Leaf", 2024, -100));
    }

    [Fact]
    public void Polimorfismo_invoca_descripcion_sobrescrita()
    {
        Vehiculo v = new AutoElectrico("Kia", "EV6", 2025, 480);
        Assert.Equal("Kia EV6 (2025) - 480 km", v.Descripcion());
    }
}
