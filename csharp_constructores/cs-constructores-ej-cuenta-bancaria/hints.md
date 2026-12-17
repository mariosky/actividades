## Pista 1 [constructor-principal]: Validar cadenas y montos
Para validar el titular usa `string.IsNullOrWhiteSpace(titular)` y lanza `new ArgumentException("El titular es obligatorio.", nameof(titular))`. Para montos inválidos lanza `new ArgumentOutOfRangeException(...)`.

## Pista 2 [constructor-principal]: Limpiar espacios con `Trim()`
Después de validar que `titular` no está vacío, asigna `Titular = titular.Trim();`.

## Pista 3 [sobrecarga-saldo-cero]: Encadenar la sobrecarga
```csharp
public CuentaBancaria(string titular) : this(titular, 0m)
{
}
```
Así no duplicas la validación del titular.
