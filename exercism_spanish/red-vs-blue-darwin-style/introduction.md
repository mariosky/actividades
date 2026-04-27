# Introducción

## Namespaces

Los namespaces son una forma de agrupar código relacionado y evitar colisiones de nombres, y suelen estar presentes en casi cualquier base de código no trivial.

The syntax is as follows:

```csharp
namespace MyNameSpace
{
    public class MyClass {}

    public class OtherClass {}
}
```

Los tipos contenidos dentro de namespaces pueden referirse fuera de ese ámbito usando su nombre precedido por la sintaxis con punto. Como alternativa, y de forma más habitual, puedes colocar una directiva `using` al inicio del archivo, o dentro de otro namespace, y así usar el tipo sin prefijo. Dentro del mismo namespace no hace falta calificar los nombres de tipo.

```csharp
namespace MySpace
{
    public class MyClass {}

    public class Foo
    {
        public void Bar()
        {
            var baz = new MyClass();
        }
    }
}

public class Qux
{
    public void Box()
    {
        var nux = new MySpace.MyClass();
    }
}

namespace OtherSpace
{
    using MySpace;

    public class Tix
    {
        public void Jeg()
        {
            var lor = new MyClass();
        }
    }
}
```

Puedes crear un alias para un namespace con la sintaxis `using MyAlias = MySpace;` y luego usar ese alias en cualquier lugar donde normalmente usarías el namespace.
