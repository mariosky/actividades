public class CuentaBancariaTests
{
    [Fact]
    public void Crea_cuenta_con_titular_y_saldo_inicial()
    {
        var cuenta = new CuentaBancaria("  Ana López  ", 500m);
        Assert.Equal("Ana López", cuenta.Titular);
        Assert.Equal(500m, cuenta.Saldo);
    }

    [Fact]
    public void Crea_cuenta_con_saldo_cero_usando_sobrecarga()
    {
        var cuenta = new CuentaBancaria("Carlos Ruiz");
        Assert.Equal("Carlos Ruiz", cuenta.Titular);
        Assert.Equal(0m, cuenta.Saldo);
    }

    [Fact]
    public void Rechaza_titular_vacio_o_espacios()
    {
        Assert.Throws<ArgumentException>(() => new CuentaBancaria("", 100m));
        Assert.Throws<ArgumentException>(() => new CuentaBancaria("   "));
    }

    [Fact]
    public void Rechaza_saldo_inicial_negativo()
    {
        Assert.Throws<ArgumentOutOfRangeException>(() => new CuentaBancaria("Ana", -1m));
    }

    [Fact]
    public void Depositar_incrementa_el_saldo()
    {
        var cuenta = new CuentaBancaria("Ana", 100m);
        cuenta.Depositar(250.5m);
        Assert.Equal(350.5m, cuenta.Saldo);
    }

    [Fact]
    public void Depositar_rechaza_monto_cero_o_negativo()
    {
        var cuenta = new CuentaBancaria("Ana", 100m);
        Assert.Throws<ArgumentOutOfRangeException>(() => cuenta.Depositar(0m));
        Assert.Throws<ArgumentOutOfRangeException>(() => cuenta.Depositar(-50m));
    }
}
