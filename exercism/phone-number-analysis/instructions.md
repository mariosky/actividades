# Instrucciones

En este ejercicio vas a analizar números telefónicos.

Se te pide implementar 2 funcionalidades.

Se garantiza que los números telefónicos pasados a las rutinas tendrán el formato
`NNN-NNN-NNNN`, por ejemplo `212-515-9876`, y serán distintos de `null`.

## 1. Analiza un número telefónico

Tu análisis debe regresar 3 datos:

1. Una indicación de si el número tiene clave de Nueva York, es decir, `212` en los primeros 3 dígitos.
2. Una indicación de si el número es falso por tener `555` como prefijo en las posiciones 5 a 7, contando desde 1.
3. Los últimos 4 dígitos del número.

Implementa el método (static) `PhoneNumber.Analyze()` para producir esta información.

```csharp
PhoneNumber.Analyze("631-555-1234");
// => (false, true, "1234")
```

## 2. Detecta si un número tiene un prefijo falso (`555`)

Implementa el método (static) `PhoneNumber.IsFake()` para detectar si un número es falso usando la información producida en la tarea 1.

```csharp
PhoneNumber.IsFake(PhoneNumbers.Analyze("631-555-1234"));
// => true
```
