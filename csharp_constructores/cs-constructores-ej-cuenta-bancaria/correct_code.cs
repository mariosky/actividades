public class CuentaBancaria
{
    public string Titular { get; }
    public decimal Saldo { get; private set; }

    public CuentaBancaria(string titular, decimal saldoInicial)
    {
        if (string.IsNullOrWhiteSpace(titular))
        {
            throw new ArgumentException("El titular no puede estar vacío.", nameof(titular));
        }

        if (saldoInicial < 0m)
        {
            throw new ArgumentOutOfRangeException(nameof(saldoInicial), "El saldo inicial no puede ser negativo.");
        }

        Titular = titular.Trim();
        Saldo = saldoInicial;
    }

    public CuentaBancaria(string titular) : this(titular, 0m)
    {
    }

    public void Depositar(decimal monto)
    {
        if (monto <= 0m)
        {
            throw new ArgumentOutOfRangeException(nameof(monto), "El monto a depositar debe ser mayor a cero.");
        }

        Saldo += monto;
    }
}
