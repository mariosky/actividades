# Introducción

## Tipos anidados

Los tipos de C# pueden definirse dentro del ámbito de una clase o struct. El tipo contenedor actúa como una especie de namespace. El acceso a ese tipo se hace a través del tipo contenedor usando sintaxis de punto.

```csharp
class Outer
{
    public interface IInner {}
    public enum EInner {}
    public class CInner {}
    public struct SInner {}
}

var outer = new Outer();
var inner = new Outer.CInner();
```

Puedes establecer niveles de acceso para los tipos internos.

Los miembros privados del tipo externo están en alcance para los miembros del tipo interno, pero no al revés.
