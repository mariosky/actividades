# Introducción

## Tipos genéricos

La definición de una colección normalmente incluye un marcador de posición entre corchetes angulares, a menudo `T` por convención. A ese tipo de colección se le llama tipo genérico. Esto permite que quien usa la colección especifique qué tipo de elementos se almacenarán. En el siguiente ejemplo se instancia una lista de cadenas.

## Listas

Las listas en C# son colecciones de valores primitivos o instancias de estructuras o clases. En la biblioteca base están implementadas como `List<T>`, donde `T` es el tipo de elemento de la lista. La API ofrece un conjunto amplio de métodos para crear y manipular listas.

Los elementos pueden agregarse y eliminarse de las listas. Estas crecen o se reducen según sea necesario.

```csharp
var listOfStrings = new List<string>();
```
