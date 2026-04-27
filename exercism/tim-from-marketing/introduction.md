# Introducción

## Tipos anulables

En C#, el literal `null` se usa para indicar la ausencia de un valor. Un tipo _nullable_ o anulable es un tipo que permite valores `null`.

Antes de C# 8.0, los tipos por referencia siempre eran anulables y los tipos por valor no lo eran. Un tipo por valor puede hacerse anulable agregando un signo de interrogación (`?`).

```csharp
string nullableReferenceType = "hello";
nullableReferenceType = null; // Valid as type is nullable

int nonNullableValueType = 5;
nonNullableValueType = null; // Compile error as type is not nullable

int? nullableValueType = 5; // Define nullable value type
nullableValueType = null;   // Valid as type is nullable
```

Acceder a un miembro de una variable nula no provoca un error de compilación, pero sí hace que se lance una `NullReferenceException` en tiempo de ejecución:

```csharp
string sentence = null;

// Lanza NullReferenceException en tiempo de ejecución
sentence.Length;
```

Para reducir este tipo de error común, C# 8 permite activar una característica que hace que los tipos por referencia no sean anulables por defecto:

```csharp
string nonNullableReferenceType = "book";
nonNullableReferenceType = null; // Advertencia del compilador, no error

string? nullableReferenceType = "movie";
nullableReferenceType = null; // Valid as type is nullable
```

Para trabajar de forma segura con valores anulables, comprueba si son `null` antes de usarlos:

```csharp
string NormalizedName(string? name)
{
    if (name == null)
    {
        return "UNKNOWN";
    }

    // El valor ya no es nulo en este punto, así que no hay advertencia
    // del compilador ni NullReferenceException en tiempo de ejecución
    return name.ToUpper();
}

NormalizedName(null); // => "UNKNOWN"
NormalizedName("Elisabeth"); // => "ELISABETH"
```

El operador `??` permite devolver un valor predeterminado cuando el valor es `null`:

```csharp
string? name1 = "John";
name1 ?? "Paul"; // => "John"

string? name2 = null;
name2 ?? "George"; // => "George"
```

El operador `?.` permite llamar miembros de forma segura sobre un valor que podría ser `null`:

```csharp
string? fruit = "apple";
fruit?.Length; // => 5

string? vegetable = null;
vegetable?.Length; // => null
```

[nullable-csharp-8]: https://docs.microsoft.com/en-us/dotnet/csharp/nullable-references
