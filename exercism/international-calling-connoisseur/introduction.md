# Introducción

## Diccionarios

Un diccionario es una colección de elementos donde cada elemento está compuesto por una llave y un valor, de modo que si una llave se pasa a un método del diccionario, se obtiene su valor asociado. Cumple el mismo papel que los mapas o arreglos asociativos en otros lenguajes.

Un diccionario puede crearse así:

```csharp
new Dictionary<int, string>();
// Diccionario vacío
```

Or

```csharp
new Dictionary<int, string>
{
    [1] = "One",
    [2] = "Two"
};

// Or

new Dictionary<int, string>
{
    {1, "One"},
    {2, "Two"}
};
// 1 => "One", 2 => "Two"
```

Observa que los tipos de llave y valor forman parte de la definición del diccionario.

Una vez construido, puedes agregar o quitar entradas del diccionario usando sus métodos integrados `Add` y `Remove`.

Recuperar o actualizar valores de un diccionario se hace indexándolo con una llave:

```csharp
var numbers = new Dictionary<int, string>
{
   {1, "One"},
   {2, "Two"}
};

// Cambia el valor del elemento con llave 2 a "Deux"
numbers[2] = "Deux";

// Obtén el valor del elemento con llave 2
numbers[2];
// => "Deux"
```

Puedes revisar si existe una llave en el diccionario con:

```csharp
var dict = new Dictionary<string, string>{/*...*/};
dict.ContainsKey("some key that exists");
// => true
```

Al iterar sobre un diccionario, recorres sus pares llave/valor. Los diccionarios también tienen propiedades que permiten iterar solo sobre sus llaves o solo sobre sus valores.

[indexer-properties]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/indexers/
