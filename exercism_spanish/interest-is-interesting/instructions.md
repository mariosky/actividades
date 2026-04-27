# Instrucciones

En este ejercicio vas a trabajar con cuentas de ahorro. Cada año, el saldo de tu cuenta se actualiza de acuerdo con su tasa de interés. La tasa que te da el banco depende de cuánto dinero tengas en la cuenta, es decir, de tu saldo:

- 3.213% for a negative balance (balance gets more negative).
- 0.5% for a positive balance less than `1000` dollars.
- 1.621% for a positive balance greater than or equal to `1000` dollars and less than `5000` dollars.
- 2.475% for a positive balance greater than or equal to `5000` dollars.

Tienes cuatro tareas, todas relacionadas con tu saldo y su tasa de interés.

## 1. Calcula la tasa de interés

Implementa el método (_static_) `SavingsAccount.InterestRate()` para calcular la tasa de interés según el saldo indicado:

```csharp
SavingsAccount.InterestRate(balance: 200.75m)
// 0.5f
```

Nota que el valor regresado es un `float`.

## 2. Calcula el interés

Implementa el método (_static_) `SavingsAccount.Interest()` para calcular el interés según el saldo indicado:

```csharp
SavingsAccount.Interest(balance: 200.75m)
// 1.00375m
```

Nota que el valor regresado es un `decimal`.

## 3. Calcula la actualización anual del saldo

Implementa el método (_static_) `SavingsAccount.AnnualBalanceUpdate()` para calcular el saldo anual actualizado, tomando en cuenta la tasa de interés:

```csharp
SavingsAccount.AnnualBalanceUpdate(balance: 200.75m)
// 201.75375m
```

Nota que el valor regresado es un `decimal`.

## 4. Calcula los años necesarios para alcanzar el saldo deseado

Implementa el método (_static_) `SavingsAccount.YearsBeforeDesiredBalance()` para calcular el número mínimo de años necesarios para alcanzar el saldo deseado con interés compuesto anual:

```csharp
SavingsAccount.YearsBeforeDesiredBalance(balance: 200.75m, targetBalance: 214.88m)
// 14
```

Nota que el valor regresado es un `int`.

~~~~exercism/note
Al aplicar interés simple a un saldo principal, el saldo se multiplica por la tasa de interés y el producto de ambos es el monto del interés.

En cambio, el interés compuesto se aplica de forma recurrente.
En cada aplicación se calcula el interés y se suma al saldo principal, de modo que los cálculos posteriores se hacen sobre un principal mayor.
~~~~
