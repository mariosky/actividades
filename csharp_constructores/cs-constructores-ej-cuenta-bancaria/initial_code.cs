public class CuentaBancaria
{
    public string Titular { get; }
    public decimal Saldo { get; private set; }

    public CuentaBancaria(string titular, decimal saldoInicial)
    {
        throw new NotImplementedException("Por favor implementa el constructor CuentaBancaria(string, decimal)");
    }

    public CuentaBancaria(string titular) : this(titular, 0m)
    {
    }

    public void Depositar(decimal monto)
    {
        throw new NotImplementedException("Por favor implementa el método Depositar(decimal)");
    }
}
