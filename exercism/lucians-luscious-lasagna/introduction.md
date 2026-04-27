# Introducción

## Fundamentos

C# es un lenguaje estáticamente tipado, lo que significa que todo tiene un tipo en tiempo de compilación. Asignar un valor a un nombre se conoce como definir una variable. Una variable puede definirse especificando su tipo de forma explícita o dejando que el compilador de C# lo infiera a partir del valor asignado, lo que se conoce como _type inference_. Por lo tanto, las siguientes dos definiciones son equivalentes:

```csharp
int explicitVar = 10; // Tipado explícito
var implicitVar = 10; // Tipado implícito
```

Actualizar el valor de una variable se hace con el operador `=`. Una vez definida, el tipo de una variable no puede cambiar.

```csharp
var count = 1; // Asigna valor inicial
count = 2;     // Actualiza al nuevo valor

// Error del compilador al asignar un tipo distinto
// count = false;
```

C# es un [lenguaje orientado a objetos][object-oriented-programming] y requiere que todas las funciones se definan dentro de una _class_. La palabra clave `class` se usa para definir una clase. Los objetos, o _instances_, se crean usando la palabra clave `new`.

```csharp
class Calculator
{
    // ...
}

var calculator = new Calculator();
```

Una función dentro de una clase se conoce como _method_. Cada método puede tener cero o más parámetros. Todos los parámetros deben tiparse explícitamente; no existe inferencia de tipos para parámetros. De la misma manera, el tipo de retorno también debe declararse de forma explícita. Los valores se regresan desde un método usando la palabra clave `return`. Para permitir que código en otros archivos llame al método, debe agregarse el modificador de acceso `public`.

```csharp
class Calculator
{
    public int Add(int x, int y)
    {
        return x + y;
    }
}
```

Los métodos se invocan usando sintaxis de punto (`.`) sobre una instancia, especificando el nombre del método y pasando argumentos para cada uno de sus parámetros. De forma opcional, los argumentos pueden incluir el nombre del parámetro correspondiente.

```csharp
var calculator = new Calculator();
var sum_v1 = calculator.Add(1, 2);
var sum_v2 = calculator.Add(x: 1, y: 2);
```

El alcance en C# se define entre los caracteres `{` y `}`.

C# soporta dos tipos de comentarios. Los de una sola línea comienzan con `//` y los multilínea se colocan entre `/*` y `*/`.

[object-oriented-programming]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/concepts/object-oriented-programming
