# Instrucciones

En este ejercicio vas a construir el manejo de errores para una calculadora sencilla que trabaja con enteros. Para simplificar el problema, ya se proporcionan métodos para sumar, multiplicar y dividir.

La meta es tener una calculadora funcional que regrese una cadena con el siguiente formato: `16 + 51 = 67`, cuando recibe los argumentos `16`, `51` y `+`.

```csharp
SimpleCalculator.Calculate(16, 51, "+"); // => returns "16 + 51 = 67"

SimpleCalculator.Calculate(32, 6, "*"); // => returns "32 * 6 = 192"

SimpleCalculator.Calculate(512, 4, "/"); // => returns "512 / 4 = 128"
```

## 1. Implementa las operaciones de la calculadora

El método principal que debes implementar en esta tarea es el método (_static_) `SimpleCalculator.Calculate()`. Recibe tres argumentos. Los primeros dos son números enteros sobre los que se realizará una operación. El tercero es una cadena y, para este ejercicio, debes implementar las siguientes operaciones:

- suma usando la cadena `+`
- multiplicación usando la cadena `*`
- división usando la cadena `/`

## 2. Maneja operaciones no válidas

Cualquier otro símbolo de operación debe lanzar la excepción `ArgumentOutOfRangeException`. Si el argumento `operation` es una cadena vacía, entonces el método debe lanzar `ArgumentException`. Si se recibe `null` como argumento de operación, entonces debe lanzar `ArgumentNullException`.

```csharp
SimpleCalculator.Calculate(100, 10, "-"); // => throws ArgumentOutOfRangeException

SimpleCalculator.Calculate(8, 2, ""); // => throws ArgumentException

SimpleCalculator.Calculate(58, 6, null); // => throws ArgumentNullException
```

## 3. Maneja errores al dividir entre cero

Cuando se intente dividir entre `0`, la calculadora debe regresar una cadena con el contenido `Division by zero is not allowed.`. Cualquier otra excepción no debe ser manejada por el método `SimpleCalculator.Calculate()`.

```csharp
SimpleCalculator.Calculate(512, 0, "/"); // => returns "Division by zero is not allowed."
```
