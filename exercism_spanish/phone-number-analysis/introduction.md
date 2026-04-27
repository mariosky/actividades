# Introducción

## Tuplas

En C#, una tupla es una estructura de datos que organiza información almacenando dos o más campos de cualquier tipo.

Una tupla normalmente se crea colocando 2 o más expresiones separadas por comas dentro de un conjunto de paréntesis.

```csharp
string boast = "All you need to know";
bool success = !string.IsNullOrWhiteSpace(boast);
(bool, int, string) triple = (success, 42, boast);
```

Una tupla puede usarse en operaciones de asignación e inicialización, como valor de retorno o como argumento de un método.

Los campos se extraen usando sintaxis de punto. De forma predeterminada, el primer campo se llama `Item1`, el segundo `Item2`, y así sucesivamente. Más abajo se explican los nombres personalizados.

```csharp
// initialization
(int, int, int) vertices = (90, 45, 45);

// assignment
vertices = (60, 60, 60);

//  return value
(bool, int) GetSameOrBigger(int num1, int num2)
{
    return (num1 == num2, num1 > num2 ? num1 : num2);
}

// method argument
int Add((int, int) operands)
{
    return operands.Item1 + operands.Item2;
}
```

Nombres como `Item1` no hacen el código especialmente legible. El código de abajo muestra 2 formas de nombrar los campos de una tupla. Observa también que `var` puede usarse con tuplas y que el tipo se inferirá automáticamente. Esto funciona igual de bien con tuplas nombradas y sin nombre.

```csharp
// name items in declaration
(bool success, string message) results = (true, "well done!");
bool mySuccess = results.success;
string myMessage = results.message;

// name items in creating expression
var results2 = (success: true, message: "well done!");
bool mySuccess2 = results2.success;
string myMessage2 = results2.message;
```
