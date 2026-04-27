# Introducción

## Herencia

En C#, una jerarquía de clases puede definirse usando herencia, lo que permite que una clase derivada, como `Car`, herede el comportamiento y los datos de su clase base, como `Vehicle`. Si no se especifica una clase base, la clase hereda de `object`.

Las clases base pueden proporcionar funcionalidad a las clases derivadas de tres maneras:

- Definir un método normal.
- Definir un método `virtual`, que es como un método normal, pero que las clases derivadas pueden cambiar.
- Definir un método `abstract`, que es un método sin implementación y que las clases derivadas deben implementar. Una clase con métodos `abstract` también debe marcarse como `abstract`. Las clases abstractas no pueden instanciarse.

El modificador de acceso `protected` permite acceder a un miembro de la clase base desde una clase derivada, pero bloquea el acceso desde otras clases.

Las clases derivadas pueden acceder a los miembros de la clase base mediante la palabra clave `base`.

```csharp
// Inherits from the 'object' class
abstract class Vehicle
{
    // Puede sobrescribirse
    public virtual void Drive()
    {
    }

    // Debe sobrescribirse
    protected abstract int Speed();
}

class Car : Vehicle
{
    public override void Drive()
    {
        // Sobrescribe el método virtual

        // Llama a la implementación de la clase base
        base.Drive();
    }

    protected override int Speed()
    {
        // Implementa el método abstracto
    }
}
```

El constructor de una clase derivada llamará automáticamente al constructor de su clase base antes de ejecutar su propia lógica. Los argumentos pueden pasarse al constructor de la clase base usando la palabra clave `base`:

```csharp
abstract class Vehicle
{
    protected Vehicle(int wheels)
    {
        Console.WriteLine("Se llama primero");
    }
}

class Car : Vehicle
{
    public Car() : base(4)
    {
        Console.WriteLine("Se llama después");
    }
}
```

Cuando más de una clase deriva de una misma clase base, es común que esas clases implementen versiones distintas de un método de la clase base. Este principio se llama polimorfismo. En la siguiente variación del ejemplo anterior se muestra cómo el código que usa `Vehicle` puede cambiar su comportamiento según el tipo de vehículo instanciado.

```csharp
abstract class Vehicle
{
   public abstract string GetDescription();
}

class Car : Vehicle
{
   public Car()
   {
   }

   public override string GetDescription()
   {
      return "Runabout";
   }
}

class Rig : Vehicle
{
   public Rig()
   {
   }

   public override string GetDescription()
   {
      return "Big Rig";
   }
}

Vehicle v1 = new Car();
Vehicle v2 = new Rig();

v1.GetDescription();
// => Runabout
v2.GetDescription();
// => Big Rig
```
