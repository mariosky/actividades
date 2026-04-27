# Introducción

## Excepciones

Las excepciones en C# ofrecen una forma estructurada, uniforme y segura en tipos para manejar condiciones de error que ocurren en tiempo de ejecución. Un buen manejo de errores y excepciones es importante para evitar que una aplicación falle.

En C#, todas las excepciones tienen como tipo base a `System.Exception`. Esta clase contiene propiedades importantes, como `Message`, que incluye una descripción legible del motivo por el cual se lanzó la excepción.

Para indicar que debe producirse un error en cierta parte del código, es necesario crear un nuevo objeto de excepción y luego lanzarlo usando la palabra clave `throw`:

```csharp
using System;
static int Square(int number)
{
    if (number >= 46341)
    {
        throw new ArgumentException($"Argument {number} cannot be higher than 46340 as its' square doesn't fit into int type.");
    }
    return number * number;
}
```

Cuando se lanza una excepción, el runtime busca el fragmento de código responsable de manejarla. Si no encuentra un manejador apropiado, el runtime muestra el mensaje de excepción no controlada y además detiene la ejecución del programa.

Para crear un manejador de excepciones, C# usa la instrucción `try-catch`, que consiste en un bloque `try` y una o más cláusulas `catch`. El bloque `try` debe contener y resguardar el código que podría lanzar la excepción. Las cláusulas `catch` deben contener el código que maneja el comportamiento del programa después del error. Es importante notar que el orden de las excepciones sí importa: cuando se listan varias, se ejecuta la primera cláusula `catch` que coincida.

```csharp
try
{
   if (number == 42)
   {
       throw new ArgumentException("The number cannot be equal to 42.", "number");
   }

   if (number < 0)
   {
      throw new ArgumentOutOfRangeException("number", "The number cannot be negative.");
   }

    // Process number ...
}
catch (ArgumentOutOfRangeException e)
{
    Console.WriteLine($"Number is out of range: {e.Message}.");
}
catch (ArgumentException)
{
    Console.WriteLine("Invalid number.");
}
```
