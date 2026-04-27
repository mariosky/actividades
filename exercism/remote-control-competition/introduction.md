# Introducción

## Interfaces

Una interfaz es un tipo que contiene miembros que definen un grupo de funcionalidades relacionadas. Separa el uso de una clase de su implementación, lo que permite varias implementaciones distintas o soporte para comportamientos genéricos como formato, comparación o conversión.

La sintaxis de una interfaz es similar a la de una clase o una estructura, excepto que los métodos y las propiedades aparecen solo como firma y no incluyen implementación.

```csharp
public interface ILanguage
{
    string LanguageName { get; set; }
    string Speak();
}

public class ItalianTaveller : ILanguage, ICloneable
{
    public string LanguageName { get; set; } =  "Italiano";

    public string Speak()
    {
        return "Ciao mondo";
    }

    public object Clone()
    {
        ItalianTaveller it = new ItalianTaveller();
        it.LanguageName = this.LanguageName;
        return it;
    }
}
```

Todas las operaciones definidas por la interfaz deben implementarse.

Las interfaces pueden contener métodos y propiedades de instancia, entre otros miembros.

## Ordenamiento

Para permitir que un objeto se compare con otro, debe implementar la interfaz `IComparable<T>`.
Esta interfaz tiene un solo método que debe implementarse: `int CompareTo(T other)`.

Hay tres posibles valores de retorno para el método `CompareTo`:

- Un valor menor que cero: el objeto actual es menor que el otro objeto.
- Un valor mayor que cero: el objeto actual es mayor que el otro objeto.
- Un valor igual a cero: el objeto actual es igual al otro objeto.
