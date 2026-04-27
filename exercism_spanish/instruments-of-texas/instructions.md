# Instrucciones

Mientras trabajas en _Instruments of Texas_, te encargaron trabajar sobre una calculadora experimental escrita en C#. Estás construyendo un test harness para verificar varias funciones de la calculadora, comenzando con la multiplicación. Verás que existe una preocupación particular cuando ambos operandos de la multiplicación son negativos.

La clase `Calculator` ya está proporcionada y no debe modificarse.

## 1. Completa la definición de la excepción definida por el usuario `CalculationException`

Completa la definición del constructor de `CalculationException`, que deberá almacenar, es decir, envolver, cualquier excepción lanzada por la calculadora, además de los operandos que se están procesando cuando ocurre la excepción.

## 2. Maneja condiciones de overflow y proporciona información adicional

Implementa el método `CalculatorTestHarness.Multiply()`, que debe llamar al método `Calculator.Multiply()` de la instancia de `Calculator` recibida en el constructor, pasando los valores enteros `x` y `y`. Si ocurre un overflow dentro de `Calculator.Multiply()`, se lanzará una `OverflowException`. Esa excepción debe capturarse dentro de `CalculatorTestHarness.Multiply()`, envolverse en una `CalculationException`, y los valores `x` y `y` deben almacenarse como operandos de la excepción. Después, debe lanzarse la nueva `CalculationException`. Si la multiplicación tiene éxito, puedes ignorar el valor regresado por `Calculator.Multiply()`.

```csharp
var cth = new CalculatorTestHarness(new Calculator());
cth.Multiply(Int32.MaxValue, Int32.MaxValue);
// => throws an instance of CalculationException

var cth2 = new CalculatorTestHarness(new Calculator());
cth2.Multiply(3, 2);
// => silently exits
```

## 3. Prueba la multiplicación con entradas válidas

Implementa el método `CalculatorTestHarness.TestMultiplication()`, que recibe dos enteros y llama a `CalculatorTestHarness.Multiply()`. Si todo sale bien, debe regresar `"Multiply succeeded"`.

```csharp
var cth = new CalculatorTestHarness(new Calculator());
cth.TestMultiplication(6, 7);
// => "Multiply succeeded"
```

## 4. Prueba la multiplicación con entradas negativas

Modifica el método `CalculatorTestHarness.TestMultiplication()` para que regrese `"Multiply failed for negative operands. <INNER_EXCEPTION_MESSAGE>"` si ambos argumentos enteros son negativos, es decir, menores que cero.

El marcador `<INNER_EXCEPTION_MESSAGE>` debe reemplazarse con el mensaje de la excepción interna de `CalculationException`.

```csharp
var cth = new CalculatorTestHarness(new Calculator());
cth.TestMultiplication(-2, -Int32.MaxValue);
// => "Multiply failed for negative operands. " + innerException.Message
```

## 5. Prueba la multiplicación con entradas positivas o mixtas

Modifica el método `CalculatorTestHarness.TestMultiplication()` para que regrese `"Multiply failed for mixed or positive operands. <INNER_EXCEPTION_MESSAGE>"` si al menos uno de los argumentos enteros no es negativo.

El marcador `<INNER_EXCEPTION_MESSAGE>` debe reemplazarse con el mensaje de la excepción interna de `CalculationException`.

```csharp
var cth = new CalculatorTestHarness(new Calculator());
cth.TestMultiplication(Int32.MaxValue, Int32.MaxValue);
// => "Multiply failed for mixed or positive operands. " + innerException.Message
```
