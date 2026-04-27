# Introducción

## Métodos de extensión

Los métodos de extensión permiten agregar métodos a tipos existentes sin crear un nuevo tipo derivado, recompilar ni modificar el tipo original. Se definen como métodos estáticos, pero se llaman con sintaxis de método de instancia. Su primer parámetro va precedido por el modificador `this`, que especifica sobre qué tipo operan, y se ponen en alcance a nivel de namespace.

```csharp
public static int WordCount(this string str)
{
    return str.Split().Length;
}

"Hello World".WordCount();
// => 2
```
