# Introducción

## Clases

La construcción principal de la programación orientada a objetos en C# es la _class_, que combina datos, es decir, _fields_, y comportamiento, es decir, _methods_. Los campos y métodos de una clase se conocen como sus _members_.

El acceso a los miembros puede restringirse mediante modificadores de acceso. Los dos más comunes son:

- `public`: cualquier código puede acceder al miembro.
- `private`: solo el código dentro de la misma clase puede acceder al miembro.

Puedes pensar en una clase como una plantilla para crear instancias de esa clase. Para crear una instancia, también llamada _object_, se usa la palabra clave `new`:

```csharp
class Car
{
}

// Crea dos instancias de Car
var myCar = new Car();
var yourCar = new Car();
```

Los campos tienen un tipo y pueden definirse en cualquier parte de la clase.
Los campos públicos suelen escribirse en PascalCase y los privados en camelCase con prefijo de guion bajo `_`:

```csharp
class Car
{
    // Accesible para cualquiera
    public int Weight;

    // Solo accesible dentro de esta clase
    private string _color;
}
```

Opcionalmente puedes asignar un valor inicial a un campo. Si un campo _no_ especifica valor inicial, se establecerá en el valor predeterminado de su tipo. Los valores de los campos de una instancia pueden leerse y actualizarse usando notación con punto.

```csharp
class Car
{
    // Se establecerá al valor indicado
    public int Weight = 2500;

    // Se establecerá al valor predeterminado (0)
    public int Year;
}

var newCar = new Car();
newCar.Weight; // => 2500
newCar.Year;   // => 0

// Actualiza el valor del campo
newCar.Year = 2018;
```

Los campos privados normalmente se actualizan como efecto secundario de llamar a un método. Este tipo de métodos suele no regresar ningún valor, y en ese caso el tipo de retorno debe ser `void`:

```csharp
class CarImporter
{
    private int _carsImported;

    public void ImportCars(int numberOfCars)
    {
        // Actualiza el campo privado desde un método público
        _carsImported = _carsImported + numberOfCars;
    }
}
```
