# Introducción

## Arreglos

En C#, las estructuras de datos que pueden contener cero o más elementos se conocen como _collections_. Un **array** o arreglo es una colección de tamaño fijo cuyos elementos deben ser del mismo tipo. Puedes asignar elementos a un arreglo y recuperarlos usando un índice. Los arreglos en C# son base cero, lo que significa que el índice del primer elemento siempre es cero:

```csharp
// Declara un arreglo con tamaño explícito (el tamaño es 2)
int[] twoInts = new int[2];

// Asigna el segundo elemento por índice
twoInts[1] = 8;

// Recupera el segundo elemento por índice
twoInts[1] == 8; // => true
```

Los arreglos también pueden definirse con una notación abreviada que permite crearlos y asignarles valor al mismo tiempo. Como el compilador ya puede deducir cuántos elementos tendrá el arreglo, la longitud puede omitirse:

```csharp
// Tres formas equivalentes de declarar e inicializar un arreglo (el tamaño es 3)
int[] threeIntsV1 = new int[] { 4, 9, 7 };
int[] threeIntsV2 = new[] { 4, 9, 7 };
int[] threeIntsV3 = { 4, 9, 7 };
```

Los arreglos pueden manipularse llamando métodos o propiedades de la instancia, o usando los métodos estáticos definidos en la clase `Array`.

## Ciclos `for`

Un ciclo `for` permite ejecutar código repetidamente hasta que se cumpla una condición.

```csharp
for (int i = 0; i < 5; i++)
{
    System.Console.Write(i);
}

// => 01234
```

Un ciclo `for` consta de cuatro partes:

1. El inicializador: se ejecuta una vez antes de entrar al ciclo. Suele usarse para definir variables que se usarán dentro del ciclo.
2. La condición: se evalúa antes de cada iteración. El ciclo continúa mientras el resultado sea `true`.
3. El iterador: se ejecuta después de cada iteración. Suele usarse para modificar, normalmente incrementar o decrementar, las variables del ciclo.
4. El cuerpo: el código que se ejecuta en cada iteración.

## Ciclos `foreach`

El hecho de que un arreglo también sea una _collection_ significa que, además de acceder a valores por índice, puedes iterar sobre _todos_ sus valores usando un ciclo `foreach`:

```csharp
char[] vowels = new [] { 'a', 'e', 'i', 'o', 'u' };

foreach (char vowel in vowels)
{
    // Imprime la vocal
    System.Console.Write(vowel);
}

// => aeiou
```
