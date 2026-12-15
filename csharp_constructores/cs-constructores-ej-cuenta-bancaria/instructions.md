Implementa la clase `CuentaBancaria` asegurándote de que ninguna cuenta pueda crearse en un estado inválido.

## 1. Constructor principal con validación

Implementa el constructor `CuentaBancaria(string titular, decimal saldoInicial)`:

- Si `titular` es nulo, vacío o solo contiene espacios (`string.IsNullOrWhiteSpace(titular)`), lanza `ArgumentException`.
- Si `saldoInicial < 0`, lanza `ArgumentOutOfRangeException`.
- Guarda el titular sin espacios al inicio ni al final (`titular.Trim()`) en `Titular` y el saldo inicial en `Saldo`.

```csharp
var cuenta = new CuentaBancaria("Ana López", 500m);
// cuenta.Titular -> "Ana López"
// cuenta.Saldo   -> 500m
```

## 2. Sobrecarga con saldo inicial en cero

Implementa `CuentaBancaria(string titular)` delegando al constructor principal con `: this(titular, 0m)` para crear una cuenta nueva con saldo `0m` y reutilizar la misma validación del titular.

```csharp
var nueva = new CuentaBancaria("Carlos Ruiz");
// nueva.Saldo -> 0m
```

## 3. Método `Depositar`

Implementa `Depositar(decimal monto)`:

- Si `monto <= 0`, lanza `ArgumentOutOfRangeException`.
- En caso contrario, suma `monto` a `Saldo`.

```csharp
nueva.Depositar(250m);
// nueva.Saldo -> 250m
```
