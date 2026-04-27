# Introducción

## Constructores

Crear una instancia de una _class_ se hace llamando a su _constructor_ mediante el operador `new`. Un constructor es un tipo especial de método cuyo objetivo es inicializar una instancia recién creada. Los constructores se ven como métodos normales, pero no tienen tipo de retorno y su nombre coincide con el de la clase.

```csharp
class Library
{
    private int books;

    public Library()
    {
        // Initialize the books field
        this.books = 10;
    }
}

// Esto llamará al constructor
var library = new Library();
```

Al igual que los métodos normales, los constructores pueden tener parámetros. Esos parámetros suelen almacenarse como campos, normalmente privados, para usarse después, o bien se utilizan en algún cálculo inicial. Los argumentos se pasan a los constructores igual que a los métodos normales.

```csharp
class Building
{
    private int numberOfStories;
    private int totalHeight;

    public Building(int numberOfStories, double storyHeight)
    {
        this.numberOfStories = numberOfStories;
        this.totalHeight = numberOfStories * storyHeight;
    }
}

// Llama al constructor con dos argumentos
var largeBuilding = new Building(55, 6.2)
```
