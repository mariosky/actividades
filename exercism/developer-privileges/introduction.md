# Introducción

## Inicializadores de objetos

Los inicializadores de objetos son una alternativa a los constructores. La sintaxis se muestra abajo. Proporcionas una lista separada por comas de pares nombre-valor, separados por `=`, dentro de llaves:

```csharp
public class Person
{
    public string Name;
    public string Address;
}

var person = new Person{Name="The President", Address = "Élysée Palace"};
```

Las colecciones también pueden inicializarse de esta manera. Normalmente se hace con listas separadas por comas, como aquí:

```csharp
IList<Person> people = new List<Person>{ new Person(), new Person{Name="Joe Shmo"}};
```

Los diccionarios usan la siguiente sintaxis:

```csharp
IDictionary<int, string> numbers = new Dictionary<int, string>{ [0] = "zero", [1] = "one"...};

// or

IDictionary<int, string> numbers = new Dictionary<int, string>{ {0, "zero" }, {1,  "one"}...};
```
