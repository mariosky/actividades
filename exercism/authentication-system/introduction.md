# Introducción

## Constantes

El modificador `const` puede, y en general debería, aplicarse a cualquier campo cuyo valor se conozca en tiempo de compilación y no vaya a cambiar durante la vida del programa.

```csharp
private const int num = 1729;
public const string title = "Grand" + " Master";
```

El modificador `readonly` puede, y en general debería, aplicarse a cualquier campo que no pueda ser `const`, pero cuyo valor no vaya a cambiar durante la vida del programa y se asigne mediante un inicializador en línea o durante la instanciación, ya sea en el constructor o en un método llamado por él.

```csharp
private readonly int num;
private readonly System.Random rand = new System.Random();

public MyClass(int num)
{
    this.num = num;
}
```

## Copias defensivas

En situaciones sensibles para la seguridad, o incluso en bases de código grandes donde distintas personas tienen prioridades distintas, conviene evitar que la API pública de una clase pueda eludirse aceptando y almacenando parámetros mutables o exponiendo miembros mutables mediante valores de retorno o parámetros `out`.

## Colecciones de solo lectura

Aunque el modificador `readonly` impide sobrescribir el valor o la referencia almacenados en un campo, no protege los miembros internos de un tipo por referencia.

```csharp
readonly List<int> ints = new List<int>();

void Foo()
{
    ints.Add(1);    // ok
    ints = new List<int>(); // fails to compile
}
```

Para proteger por completo los miembros de un tipo por referencia, los campos pueden marcarse como `readonly` y las propiedades automáticas pueden definirse sin accesor `set`.

La Base Class Library (BCL) ofrece versiones de solo lectura de algunas colecciones cuando necesitas impedir que sus elementos se modifiquen. Estas versiones se presentan como envoltorios:

- `ReadOnlyDictionary<T>` expone un `Dictionary<T>` como solo lectura.
- `ReadOnlyCollection<T>` expone un `List<T>` como solo lectura.
