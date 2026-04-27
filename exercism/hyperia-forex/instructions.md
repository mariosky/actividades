# Instrucciones

Te convencieron de volver a Hyperia, con toda su inflación, a cambio de una tarifa diaria muy alta.

El banco central está considerando introducir el dólar estadounidense como segunda moneda, así que todos los sistemas contables deben adaptarse para manejar múltiples monedas.

Te pidieron implementar el objeto que representa cantidades monetarias.

## 1. Permite comparar montos monetarios por igualdad

Modifica el struct `CurrencyAmount` para manejar igualdad. Si los dos montos no tienen la misma moneda, es decir, `"USD"` o `"HD"`, entonces debe lanzarse una instancia de `ArgumentException`.

```csharp
CurrencyAmount amountA = new CurrencyAmount(55, "HD");
CurrencyAmount amountB = new CurrencyAmount(55, "HD");
CurrencyAmount amountC = new CurrencyAmount(55, "USD");
amountA == amountB
// => true
amountA != amountB
// => false
amountA == amountC
// => ArgumentException
amountA != amountC
// => ArgumentException
```

## 2. Compara montos monetarios

Modifica el struct `CurrencyAmount` para manejar comparaciones, solo `>` y `<`. Si los dos montos no tienen la misma moneda, `"USD"` o `"HD"`, entonces debe lanzarse una instancia de `ArgumentException`.

```csharp
CurrencyAmount amountA = new CurrencyAmount(55, "HD");
amountA > new CurrencyAmount(50, "HD")
// => true
amountA < new CurrencyAmount(50, "HD")
// => false
amountA > new CurrencyAmount(50, "USD")
// => ArgumentException
```

## 3. Suma y resta montos monetarios

Modifica el struct `CurrencyAmount` para manejar suma y resta, solo `+` y `-`. Si los dos montos no tienen la misma moneda, `"USD"` o `"HD"`, entonces debe lanzarse una instancia de `ArgumentException`.

```csharp
CurrencyAmount amountA = new CurrencyAmount(55, "HD");
CurrencyAmount amountB = new CurrencyAmount(100, "HD");
CurrencyAmount amountC = new CurrencyAmount(55, "USD");
amountA + amountB
// => {155, HD}
amountB - amountA
// => {45, HD}
amountA + amountC
// => ArgumentException
```

## 4. Multiplica y divide montos monetarios

Modifica el struct `CurrencyAmount` para manejar multiplicación y división, solo `*` y `/`.

```csharp
CurrencyAmount amountA = new CurrencyAmount(10, "HD");
amountA * 2m
// => {20, HD}
amountA / 2m
// => {5, HD}
```

## 5. Convierte el monto monetario a `double`

Modifica el struct `CurrencyAmount` para que una instancia pueda convertirse explícitamente a `double`.

```csharp
CurrencyAmount amountA = new CurrencyAmount(55.5m, "HD");
(double)amountA
// => 55.5d
```

## 6. Convierte el monto monetario a `decimal`

Modifica el struct `CurrencyAmount` para que una instancia pueda convertirse implícitamente a `decimal`.

```csharp
CurrencyAmount amountA = new CurrencyAmount(55.5m, "HD");
decimal d = amountA;
// => d == 55.5m
```
